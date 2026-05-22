from django.conf import settings
from django.db import models

MAX_PROJECT_NAME = 200
STATUS_MAX_LEN = 6

STATUS_OPEN = "open"
STATUS_CLOSED = "closed"

STATUS_CHOICES = [
    (STATUS_OPEN, "Open"),
    (STATUS_CLOSED, "Closed"),
]

class Project(models.Model):
    name = models.CharField(max_length=MAX_PROJECT_NAME, verbose_name="Название проекта")
    description = models.TextField(blank=True, verbose_name="Описание")
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                              related_name="owned_projects", verbose_name="Автор")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Создан")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Обновлён")   # новое поле
    github_url = models.URLField(blank=True, verbose_name="GitHub")
    status = models.CharField(max_length=STATUS_MAX_LEN, verbose_name="Статус",
                              default=STATUS_OPEN, choices=STATUS_CHOICES)
    participants = models.ManyToManyField(settings.AUTH_USER_MODEL,
                                          verbose_name="Участники",
                                          related_name="participated_projects",
                                          blank=True)

    class Meta:
        verbose_name = "Проект"
        verbose_name_plural = "Проекты"
        ordering = ["-created_at"]
        indexes = [models.Index(fields=["status"])]   # дополнительный индекс

    def __str__(self):
        return self.name

    def is_open(self):
        return self.status == STATUS_OPEN

    def add_participant(self, user):
        if user != self.owner and not self.participants.filter(pk=user.pk).exists():
            self.participants.add(user)