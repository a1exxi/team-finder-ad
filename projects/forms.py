from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import URLValidator

from projects.models import Project


def validate_github_url(value):
    if value:
        try:
            URLValidator()(value)
        except ValidationError:
            raise forms.ValidationError("Некорректный формат URL")
        if "github.com" not in value.lower():
            raise forms.ValidationError("Ссылка должна вести на GitHub")


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ("name", "description", "github_url", "status")

    def clean_github_url(self):
        github_url = self.cleaned_data.get("github_url")
        validate_github_url(github_url)
        return github_url
