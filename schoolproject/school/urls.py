from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("teacher/", views.teacher, name="teacher"),
    path("student/<int:id>/", views.student_detail, name="student_detail"),
    path("add_student/", views.add_student, name="add_student"),
    path("add_hr/", views.add_hr, name="add_hr"),
    path("edit_hr/<int:id>/", views.edit_hr, name="edit_hr"),
    path("delete_hr/<int:id>/", views.delete_hr, name="delete_hr"),
    path("player/", views.player, name="player"),
    path("user_register/", views.user_register, name="user_register"),
    
]