from django.contrib.auth.models import User
from django.db import models

from .validators import validate_image


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_image = models.ImageField(upload_to='profile_images/', blank=True,
                                      validators=[validate_image])

    def __str__(self):
        return self.user.username
