from django.contrib.auth.decorators import login_required
from django.db.models import Prefetch
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from datetime import date, timedelta

from .models import (
    Assessment,
    Badge,
    Certificate,
    Choice,
    CourseRecommendation,
    CourseResource,
    Question,
    Role,
    RoadmapStep,
    StepResource,
    UserAssessment,
    UserResourceCompletion,
    UserRoleSelection,
    UserStats,
)
from .achievements import compute_achievements


def _get_selection(user):
    try:
        return UserRoleSelection.objects.get(user=user)
    except UserRoleSelection.DoesNotExist:
        return None


def _get_or_create_stats(user):
    stats, created = UserStats.objects.get_or_create(user=user)
    return stats


def update_user_stats(user, resource):
    """Update user points and streak when completing a resource"""
    stats = _get_or_create_stats(user)
    today = date.today()
    
    # Award points (10 points per resource)
    points_per_resource = 10
    stats.total_points += points_per_resource
    
    # Update streak
    if stats.last_completion_date:
        days_diff = (today - stats.last_completion_date).days
        if days_diff == 1:
            # Consecutive day
            stats.current_streak += 1
        elif days_diff > 1:
            # Streak broken
            stats.current_streak = 1
        # days_diff == 0 means same day, don't change streak
    else:
        # First completion
        stats.current_streak = 1
    
    # Update longest streak if needed
    if stats.current_streak > stats.longest_streak:
        stats.longest_streak = stats.current_streak
    
    stats.last_completion_date = today
    stats.save()
    
    return stats


def compute_role_progress(user, role):
    """
    Returns a list of dicts:
      - step
      - unlocked (based on previous step completed)
      - completed (based on all required resources completed)
      - required_resources (StepResource objects, filtered to required only)
    """
    steps = (
        RoadmapStep.objects.filter(role=role)
        .order_by('order')
        .prefetch_related(
            Prefetch(
                'step_resources',
                queryset=StepResource.objects.filter(is_required=True).select_related('resource').order_by('order'),
                to_attr='required_resources',
            )
        )
    )

    required_resource_ids = set()
    required_resources_by_step = []
    for step in steps:
        required_resources = getattr(step, 'required_resources', [])
        required_resources_by_step.append(required_resources)
        required_resource_ids.update(sr.resource_id for sr in required_resources)

    completed_resource_ids = set(
        UserResourceCompletion.objects.filter(user=user, resource_id__in=required_resource_ids).values_list(
            'resource_id', flat=True
        )
    )

    progress = []
    prev_completed = True  # first step should be unlocked
    for idx, step in enumerate(steps):
        required_resources = required_resources_by_step[idx]

        completed = all(sr.resource_id in completed_resource_ids for sr in required_resources)
        unlocked = True if idx == 0 else prev_completed

        # Attach completion state to each required link for UI rendering.
        for sr in required_resources:
            sr.completed = sr.resource_id in completed_resource_ids

        progress.append(
            {
                'step': step,
                'unlocked': unlocked,
                'completed': completed,
                'required_resources': required_resources,
            }
        )
        prev_completed = completed

    completed_steps = sum(1 for p in progress if p['completed'])
    total_steps = len(progress)
    percent = 0 if total_steps == 0 else int((completed_steps / total_steps) * 100)

    return progress, percent, completed_steps, total_steps


def index(request):
    roles = Role.objects.all().order_by('name')

    # Only redirect authenticated users if they have a role selected
    if request.user.is_authenticated:
        selection = _get_selection(request.user)
        if selection and selection.role_id:
            return redirect('roadmap')
    
    # Show home page for non-authenticated users or users without selected roles
    return render(request, 'roadmaps/index.html', {'roles': roles})


@login_required
def role_select(request):
    roles = Role.objects.all().order_by('name')
    selection = _get_selection(request.user)

    if request.method == 'POST':
        role_id = request.POST.get('role_id')
        role = get_object_or_404(Role, id=role_id)
        UserRoleSelection.objects.update_or_create(user=request.user, defaults={'role': role})
        return redirect('roadmap')

    current_role_id = selection.role_id if selection else None
    return render(
        request,
        'roadmaps/role_select.html',
        {
            'roles': roles,
            'current_role_id': current_role_id,
        },
    )


@login_required
def roadmap(request):
    selection = _get_selection(request.user)
    if not selection or not selection.role_id:
        return redirect('role_select')

    role = selection.role
    progress, percent, completed_steps, total_steps = compute_role_progress(request.user, role)

    return render(
        request,
        'roadmaps/roadmap.html',
        {
            'role': role,
            'progress': progress,
            'percent': percent,
            'completed_steps': completed_steps,
            'total_steps': total_steps,
        },
    )


@login_required
def dashboard(request):
    selection = _get_selection(request.user)
    if not selection or not selection.role_id:
        return redirect('role_select')

    role = selection.role
    progress, percent, completed_steps, total_steps = compute_role_progress(request.user, role)

    next_step = next((p for p in progress if p['unlocked'] and not p['completed']), None)
    achievements = compute_achievements(request.user, role)
    user_stats = _get_or_create_stats(request.user)

    return render(
        request,
        'roadmaps/dashboard.html',
        {
            'role': role,
            'percent': percent,
            'completed_steps': completed_steps,
            'total_steps': total_steps,
            'next_step': next_step,
            'progress': progress,
            'achievements': achievements,
            'user_stats': user_stats,
        },
    )


@login_required
def complete_resource(request, resource_id: int):
    selection = _get_selection(request.user)
    if not selection or not selection.role_id:
        return redirect('role_select')

    role = selection.role
    resource = get_object_or_404(CourseResource, id=resource_id)

    # Only allow marking completion if this resource is required for an unlocked, not-yet-completed step.
    progress, _, _, _ = compute_role_progress(request.user, role)
    eligible_step = None
    for p in progress:
        if not p['unlocked'] or p['completed']:
            continue
        if any(sr.resource_id == resource.id for sr in p['required_resources']):
            eligible_step = p['step']
            break

    if eligible_step is None:
        # Silently ignore; keep UX simple.
        return redirect(reverse('roadmap'))

    # Create completion record and update stats
    completion, created = UserResourceCompletion.objects.get_or_create(user=request.user, resource=resource)
    if created:
        # Only award points if this is a new completion
        update_user_stats(request.user, resource)
    
    return redirect(reverse('roadmap'))


@login_required
def assessment_list(request, step_id: int):
    """List available assessments for a step"""
    selection = _get_selection(request.user)
    if not selection or not selection.role_id:
        return redirect('role_select')
    
    step = get_object_or_404(RoadmapStep, id=step_id, role=selection.role)
    
    # Check if step is completed
    progress, _, _, _ = compute_role_progress(request.user, selection.role)
    step_progress = next((p for p in progress if p['step'].id == step.id), None)
    
    if not step_progress or not step_progress['completed']:
        return redirect('roadmap')
    
    assessments = Assessment.objects.filter(step=step).prefetch_related('questions__choices')
    user_assessments = UserAssessment.objects.filter(user=request.user, assessment__in=assessments)
    completed_assessment_ids = set(ua.assessment_id for ua in user_assessments)
    
    return render(request, 'roadmaps/assessment_list.html', {
        'step': step,
        'assessments': assessments,
        'completed_assessment_ids': completed_assessment_ids,
        'user_assessments': user_assessments,
    })


@login_required
def take_assessment(request, assessment_id: int):
    """Take an assessment"""
    assessment = get_object_or_404(Assessment.objects.prefetch_related('questions__choices'), id=assessment_id)
    
    # Check if user has already completed this assessment
    existing = UserAssessment.objects.filter(user=request.user, assessment=assessment).first()
    if existing:
        return redirect('assessment_result', assessment_id=assessment_id)
    
    if request.method == 'POST':
        score = 0
        total_points = 0
        
        for question in assessment.questions.all():
            total_points += question.points
            question_key = f'question_{question.id}'
            
            if question.question_type == Question.QUESTION_TYPE_MULTIPLE_CHOICE:
                selected_choice_id = request.POST.get(question_key)
                if selected_choice_id:
                    try:
                        choice = Choice.objects.get(id=selected_choice_id, question=question)
                        if choice.is_correct:
                            score += question.points
                    except Choice.DoesNotExist:
                        pass
            elif question.question_type == Question.QUESTION_TYPE_TRUE_FALSE:
                answer = request.POST.get(question_key)
                if answer == 'true':
                    # For true/false, we'd need to store the correct answer in the question
                    # For now, assume first choice is correct
                    correct_choice = question.choices.filter(is_correct=True).first()
                    if correct_choice and correct_choice.choice_text.lower() == 'true':
                        score += question.points
        
        # Calculate percentage score
        percentage_score = int((score / total_points * 100)) if total_points > 0 else 0
        passed = percentage_score >= assessment.passing_score
        
        # Save user assessment
        user_assessment = UserAssessment.objects.create(
            user=request.user,
            assessment=assessment,
            score=percentage_score,
            passed=passed
        )
        
        # Award badge if passed
        if passed and assessment.badge_name:
            Badge.objects.get_or_create(
                user=request.user,
                assessment=assessment,
                defaults={
                    'name': assessment.badge_name,
                    'description': f'Completed {assessment.title} with {percentage_score}% score'
                }
            )
        
        # Award certificate if passed and has certificate title
        if passed and assessment.certificate_title:
            import uuid
            cert_id = f"CERT-{uuid.uuid4().hex[:12].upper()}"
            Certificate.objects.get_or_create(
                user=request.user,
                assessment=assessment,
                defaults={
                    'title': assessment.certificate_title,
                    'description': f'Successfully completed {assessment.title}',
                    'certificate_id': cert_id
                }
            )
        
        return redirect('assessment_result', assessment_id=assessment_id)
    
    return render(request, 'roadmaps/take_assessment.html', {
        'assessment': assessment,
    })


@login_required
def assessment_result(request, assessment_id: int):
    """Show assessment result"""
    assessment = get_object_or_404(Assessment, id=assessment_id)
    user_assessment = get_object_or_404(UserAssessment, user=request.user, assessment=assessment)
    
    badge = Badge.objects.filter(user=request.user, assessment=assessment).first()
    certificate = Certificate.objects.filter(user=request.user, assessment=assessment).first()
    
    return render(request, 'roadmaps/assessment_result.html', {
        'assessment': assessment,
        'user_assessment': user_assessment,
        'badge': badge,
        'certificate': certificate,
    })


@login_required
def badges_and_certificates(request):
    """Show all user badges and certificates"""
    selection = _get_selection(request.user)
    
    badges = Badge.objects.filter(user=request.user).select_related('assessment__step__role')
    certificates = Certificate.objects.filter(user=request.user).select_related('assessment__step__role')
    
    return render(request, 'roadmaps/badges_and_certificates.html', {
        'badges': badges,
        'certificates': certificates,
        'current_role': selection.role if selection else None,
    })


@login_required
def course_recommendations(request, step_id: int):
    """Show course recommendations for a step"""
    selection = _get_selection(request.user)
    if not selection or not selection.role_id:
        return redirect('role_select')
    
    step = get_object_or_404(RoadmapStep, id=step_id, role=selection.role)
    
    # Check if step is completed
    progress, _, _, _ = compute_role_progress(request.user, selection.role)
    step_progress = next((p for p in progress if p['step'].id == step.id), None)
    
    if not step_progress or not step_progress['completed']:
        return redirect('roadmap')
    
    recommendations = CourseRecommendation.objects.filter(step=step).order_by('order', 'platform')
    
    return render(request, 'roadmaps/course_recommendations.html', {
        'step': step,
        'recommendations': recommendations,
    })
