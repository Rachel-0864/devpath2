from django.core.management.base import BaseCommand
from django.db import transaction

from roadmaps.models import (
    CourseRecommendation,
    CourseResource,
    Role,
    RoadmapStep,
    StepResource,
)
from roadmaps.seed_data import SEED_ROLES


def upsert_role(role_payload: dict) -> Role:
    role, _ = Role.objects.update_or_create(
        slug=role_payload["slug"],
        defaults={
            "name": role_payload["name"],
            "summary": role_payload.get("summary", ""),
            "description": role_payload.get("description", ""),
        },
    )
    return role


def upsert_resource(resource_payload: dict) -> CourseResource:
    # Unique constraint is (resource_type, url), so that defines idempotency.
    resource, _ = CourseResource.objects.update_or_create(
        resource_type=resource_payload["resource_type"],
        url=resource_payload["url"],
        defaults={
            "title": resource_payload["title"],
            "estimated_minutes": resource_payload.get("estimated_minutes"),
        },
    )
    return resource


def upsert_course_recommendation(step, rec_payload: dict):
    """Create or update a course recommendation"""
    recommendation, _ = CourseRecommendation.objects.update_or_create(
        step=step,
        url=rec_payload["url"],
        defaults={
            "platform": rec_payload["platform"],
            "title": rec_payload["title"],
            "description": rec_payload["description"],
            "difficulty_level": rec_payload.get("difficulty_level", ""),
            "duration": rec_payload.get("duration", ""),
            "rating": rec_payload.get("rating"),
            "is_paid": rec_payload.get("is_paid", False),
            "price": rec_payload.get("price", ""),
            "instructor": rec_payload.get("instructor", ""),
            "order": rec_payload.get("order", 0),
        },
    )
    return recommendation


class Command(BaseCommand):
    help = "Seed initial roles/roadmaps/resources for the gamified course recommendation system."

    @transaction.atomic
    def handle(self, *args, **options):
        seeded_roles = 0
        seeded_steps = 0
        seeded_resources = 0
        seeded_links = 0
        seeded_recommendations = 0

        for role_payload in SEED_ROLES:
            role = upsert_role(role_payload)
            seeded_roles += 1

            for step_payload in role_payload["steps"]:
                step, _ = RoadmapStep.objects.update_or_create(
                    role=role,
                    level=step_payload["level"],
                    order=step_payload["order"],
                    defaults={
                        "title": step_payload["title"],
                        "description": step_payload.get("description", ""),
                    },
                )
                seeded_steps += 1

                required_resources = step_payload.get("required_resources", [])
                for idx, required in enumerate(required_resources, start=1):
                    resource = upsert_resource(required)
                    seeded_resources += 1

                    link, created = StepResource.objects.get_or_create(
                        step=step,
                        resource=resource,
                        defaults={"is_required": True, "order": idx},
                    )
                    # If the link existed, keep it required (seed intent).
                    if not created:
                        if not link.is_required:
                            link.is_required = True
                        if link.order != idx:
                            link.order = idx
                        link.save(update_fields=["is_required", "order"])

                    seeded_links += 1

                # Seed course recommendations
                course_recommendations = step_payload.get("course_recommendations", [])
                for rec_payload in course_recommendations:
                    upsert_course_recommendation(step, rec_payload)
                    seeded_recommendations += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded roles={seeded_roles}, steps={seeded_steps}, resources={seeded_resources}, links={seeded_links}, recommendations={seeded_recommendations}"
            )
        )

