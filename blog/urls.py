"""Project URL configuration.

All site routes live in blogApp/urls.py and are attached here with include().
"""
from django.urls import include, path

urlpatterns = [
    path("", include("blogApp.urls")),
]
