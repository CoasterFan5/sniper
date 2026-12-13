from django.urls import path

from .views import search_profiles, send_friend_request

app_name = "friends"
urlpatterns = [
    path("search/", search_profiles, name="search"),
    path("request/<int:profile_id>/", send_friend_request, name="send_request")
]

