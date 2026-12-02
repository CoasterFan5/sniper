from django.urls import path

from .views import edit_profile, profileview

urlpatterns = [
    path("<str:username>/", profileview, name="profile"),
    path("profile/edit/", edit_profile, name="edit_profile"),
]
