from django.urls import path

from .models import User
from .views import *

app_name = "users"
urlpatterns = [
    path("@<str:username>/", profile_detail, name="profile_detail"),
]
