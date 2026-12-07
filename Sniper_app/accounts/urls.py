from django.urls import path

from .views import SignUpView
from accounts.views import SignUpView
from . import views

app_name = "friends"
urlpatterns = [
    path("signup/", SignUpView.as_view(), name="signup"),
    path("search/", views.search_profiles, name="search"),
    path("request/<int:profile_id>/", views.send_friend_request, name="send_request"),
]








