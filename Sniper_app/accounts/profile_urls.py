from django.urls import path
from .views import profileview, edit_profile

urlpatterns = [
    path("<str:username>/", profileview, name="profile"),
    path("profile/edit/", edit_profile, name="edit_profile"),
]
