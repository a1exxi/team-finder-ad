from django.contrib import admin
from django.contrib import messages
from .models import Project

#снизу код - это кастом решение для "массового" закрытия проектов
@admin.action(description="Закрыть выбранные проекты")
def make_closed(modeladmin, request, queryset):
    updated = queryset.update(status="closed")
    messages.success(request, f"Закрыто {updated} проектов.")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    actions = [make_closed]
    list_display = ("id", "name", "owner", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("name", "description", "owner__email", "owner__name", "owner__surname")
    ordering = ("-created_at",)
    filter_horizontal = ("participants",)