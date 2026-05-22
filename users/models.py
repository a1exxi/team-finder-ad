from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager

from users.utils import generate_avatar_image

NAME_MAX_LENGTH = 124
SURNAME_MAX_LENGTH = 124
ABOUT_MAX_LENGTH = 256
PHONE_MAX_LENGTH = 12


class UserManager(BaseUserManager):
    def create_user(self, email, name, surname, password=None, **extra_fields):
        if not email:
            raise ValueError("Email обязателен")
        email = self.normalize_email(email)
        user = self.model(email=email, name=name, surname=surname, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, name, surname, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        return self.create_user(email, name, surname, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name", "surname"]

    email = models.EmailField(unique=True, verbose_name="Email address")
    name = models.CharField(max_length=NAME_MAX_LENGTH, verbose_name="Имя")
    surname = models.CharField(max_length=SURNAME_MAX_LENGTH, verbose_name="Фамилия")
    avatar = models.ImageField(upload_to="avatars/", verbose_name="Аватарка", blank=True)
    phone = models.CharField(
        max_length=PHONE_MAX_LENGTH,
        unique=True,
        blank=True,
        null=True,
        verbose_name="Номер телефона",
    )
    github_url = models.URLField(verbose_name="Профиль GitHub", blank=True)
    about = models.TextField(max_length=ABOUT_MAX_LENGTH, verbose_name="О себе", blank=True)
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
        ordering = ["id"]

    def save(self, *args, **kwargs):
        if not self.pk and not self.avatar:
            self.avatar = generate_avatar_image(self.name)
        return super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} {self.surname}"