from django.urls import path

from .views import createSnipe, feed

urlpatterns = [path("", feed, name="feed")]
urlpatterns = [path("take/", createSnipe, name="take")]
