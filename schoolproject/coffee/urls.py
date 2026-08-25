from django.urls import path
from . import views

urlpatterns = [
    path("coffee-test/", views.CoffeeTest.as_view()),
]