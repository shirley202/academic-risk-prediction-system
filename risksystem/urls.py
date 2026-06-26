from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("students/", views.students, name="students"),
    path("students/add/", views.add_student, name="add_student"),

    path(
        "students/<int:student_id>/edit/",
        views.edit_student,
        name="edit_student"
    ),

    path(
        "students/<int:student_id>/delete/",
        views.delete_student,
        name="delete_student"
    ),
    path(
    "students/<int:student_id>/predict/",
    views.predict_student,
    name="predict_student"
),
    path(
    "dashboard/",
    views.dashboard,
    name="dashboard"
),
    path(
    "predictions/",
    views.prediction_history,
    name="prediction_history"
),
path("login/", views.login_view, name="login"),
path("logout/", views.logout_view, name="logout"),
path("register/", views.register, name="register"),
]

