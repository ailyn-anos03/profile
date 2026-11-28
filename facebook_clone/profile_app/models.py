
from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    profile_picture = models.ImageField(
        upload_to='profile_pictures/',
        default='profile_pictures/default.png',
        blank=True
    )

    cover_photo = models.ImageField(
        upload_to='cover_photos/',
        default='cover_photos/default-cover.jpg',
        blank=True
    )

    bio = models.TextField(
        max_length=300,
        blank=True
    )

    location = models.CharField(
        max_length=100,
        blank=True
    )

    birthday = models.DateField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
