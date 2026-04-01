from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    """
    Extended user model.
    email is made unique so no two accounts share the same address.
    """
    email = models.EmailField(unique=True)

    # Make email the login identifier alongside username
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']

    def __str__(self):
        return self.username
