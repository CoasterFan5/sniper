from django.urls import path

from .views import createSnipe, feed, search_users

urlpatterns = [
    path("", feed, name="feed"),
    path("take/", createSnipe, name="take"),
    path("take/searchUsers", search_users, name="search"),
]
