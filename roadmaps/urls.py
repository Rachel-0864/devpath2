from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('choose-role/', views.role_select, name='role_select'),
    path('roadmap/', views.roadmap, name='roadmap'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('complete/<int:resource_id>/', views.complete_resource, name='complete_resource'),
    path('assessments/step/<int:step_id>/', views.assessment_list, name='assessment_list'),
    path('assessments/take/<int:assessment_id>/', views.take_assessment, name='take_assessment'),
    path('assessments/result/<int:assessment_id>/', views.assessment_result, name='assessment_result'),
    path('badges-and-certificates/', views.badges_and_certificates, name='badges_and_certificates'),
]

