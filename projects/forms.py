from django import forms
from django.core.validators import URLValidator
from django.core.exceptions import ValidationError
from .models import Project


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ("name", "description", "github_url", "status")

    def clean_github_url(self):
        github_url = self.cleaned_data.get("github_url")

        if github_url:
            try:
                URLValidator()(github_url)
            except ValidationError:
                raise forms.ValidationError("Некорректный формат URL")

            if "github.com" not in github_url.lower():
                raise forms.ValidationError("Ссылка должна вести на GitHub")

        return github_url