"""URL routes for blogApp (included by the project's blog/urls.py)."""
from django.urls import path

from . import views

app_name = "blogApp"

urlpatterns = [
    path("", views.home, name="home"),
    path("live/", views.live, name="live"),
    path("artists/", views.artists, name="artists"),
    path("playlist/", views.playlist, name="playlist"),
]
