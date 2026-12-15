from django.urls import path

from .views import createSnipe, finishSnipe, get_users

urlpatterns = [
    path("take/", createSnipe, name="take"),
    path("take/<int:id>", finishSnipe, name="take"),
    path("take/searchUsers", get_users, name="search"),
]
