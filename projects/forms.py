from django import forms
from users.utils import validate_github_url

from projects.models import Project


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ("name", "description", "github_url", "status")

    def clean_github_url(self):
        github_url = self.cleaned_data.get("github_url")
        if github_url:
            try:
                validate_github_url(github_url)
            except ValueError as e:
                raise forms.ValidationError(str(e))
        return github_url
