from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth import get_user_model

class User(AbstractUser):
    dob = models.DateField(null=True, blank=True)
    member_since = models.DateField(auto_now_add=True)
    xp = models.PositiveIntegerField(default=0)
    avatar = models.ImageField(
        upload_to="avatars/",
        default="avatars/default_avatar.jpg",
        blank=True,
    ) # by default images uploaded to will be added to the media folder inside avatars
    location = models.CharField(max_length=100, blank=True)
    bio = models.TextField(max_length=500, blank=True)
    website = models.URLField(blank=True)

    def __str__(self):
        return self.username