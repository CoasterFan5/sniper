from django.urls import path
from . import views
from .views import search_profiles, send_friend_request

app_name = "friends"
urlpatterns = [
    path("search/", search_profiles, name="search"),
    path("request/<int:profile_id>/", send_friend_request, name="send_request"),
    path("requests/", views.friend_requests, name="friend_requests"),
    path("requests/<int:friendship_id>/respond/", views.respond_to_request, name="respond_to_request"),
    path("requests/<int:friendship_id>/cancel/", views.cancel_request, name="cancel_request"),
]
