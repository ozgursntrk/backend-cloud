from django.urls import re_path

from imagetools import views

# the trailing slash is optional: a POST must not be redirected
urlpatterns = [
    re_path(r"^$", views.health),
    re_path(r"^get/resolution/?$", views.resolution),
    re_path(r"^convert/grayscale/?$", views.grayscale),
]
