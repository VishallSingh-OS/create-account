from django.urls import path
from . import views

urlpatterns = [
    path("", views.create_profile, name="create_profile"),
    path("success/", views.profile_success, name="profile_success"),
]
