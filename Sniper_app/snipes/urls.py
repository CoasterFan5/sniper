from django.urls import path

from .views import createSnipe, feed, finishSnipe, search_users

urlpatterns = [
    path("", feed, name="feed"),
    path("take/", createSnipe, name="take"),
    path("take/<int:id>", finishSnipe, name="take"),
    path("take/searchUsers", search_users, name="search"),
]
