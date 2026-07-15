from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """
    Custom User Model.
    Gunakan model ini sebagai titik ekstensi untuk field tambahan di masa depan.
    misalnya: avatar, phone_number, dll.
    """

    class Meta:
        db_table = "users"
        verbose_name = "Pengguna"
        verbose_name_plural = "Pengguna"
        ordering = ["-date_joined"]

    def __str__(self):
        return self.email
