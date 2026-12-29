from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("students/", views.student_list, name="student_list"),
    path("students/add/", views.student_create, name="student_create"),
    path("students/<int:pk>/edit/", views.student_update, name="student_update"),
    path("students/<int:pk>/delete/", views.student_delete, name="student_delete"),
    path("students/<int:pk>/result/", views.student_result, name="student_result"),
    path("subjects/", views.subject_list, name="subject_list"),
    path("subjects/add/", views.subject_create, name="subject_create"),
    path("subjects/<int:pk>/delete/", views.subject_delete, name="subject_delete"),
    path("marks/add/", views.mark_create, name="mark_create"),
    path("student/login/", views.StudentLoginView.as_view(), name="student_login"),
    path("student/logout/", views.StudentLogoutView.as_view(), name="student_logout"),
    path("student/dashboard/", views.student_dashboard, name="student_dashboard"),
]
