from django.urls import path

from .views import createSnipe, finishSnipe, search_users

urlpatterns = [
    path("take/", createSnipe, name="take"),
    path("take/<int:id>", finishSnipe, name="take"),
    path("take/searchUsers", search_users, name="search"),
]
