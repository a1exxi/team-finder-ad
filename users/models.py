from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models

from team_finder.constants import (
    USER_ABOUT_MAX_LENGTH,
    USER_NAME_MAX_LENGTH,
    USER_PHONE_MAX_LENGTH,
    USER_SURNAME_MAX_LENGTH,
)
from users.managers import UserManager
from users.utils import generate_avatar_image


class User(AbstractBaseUser, PermissionsMixin):
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name", "surname"]

    email = models.EmailField(unique=True, verbose_name="Email address")
    name = models.CharField(max_length=USER_NAME_MAX_LENGTH, verbose_name="Имя")
    surname = models.CharField(max_length=USER_SURNAME_MAX_LENGTH, verbose_name="Фамилия")
    avatar = models.ImageField(upload_to="avatars/", verbose_name="Аватарка", blank=True)
    phone = models.CharField(
        max_length=USER_PHONE_MAX_LENGTH,
        unique=True,
        blank=True,
        null=True,
        verbose_name="Номер телефона",
    )
    github_url = models.URLField(verbose_name="Профиль GitHub", blank=True)
    about = models.TextField(max_length=USER_ABOUT_MAX_LENGTH, verbose_name="О себе", blank=True)
    is_active = models.BooleanField(default=True, verbose_name="Активность профиля")
    is_staff = models.BooleanField(default=False, verbose_name="Админ")
    favorites = models.ManyToManyField(
        "projects.Project",
        verbose_name="Избранные проекты",
        blank=True,
        related_name="interested_users",
    )

    objects = UserManager()

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        ordering = ["surname", "name"]
        db_table = "users"

    def __str__(self):
        return f"{self.surname} {self.name}"

    def _must_create_avatar(self):
        return not self.pk and not self.avatar

    def save(self, *args, **kwargs):
        if self._must_create_avatar():
            self.avatar = generate_avatar_image(self.name)
        return super().save(*args, **kwargs)
