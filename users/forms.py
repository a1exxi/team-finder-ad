from django import forms
from .models import User

from .utils import normalize_phone, validate_github_url


class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Пароль",
    )

    class Meta:
        model = User
        fields = ("name", "surname", "email", "password")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])

        if commit:
            user.save()

        return user


class LoginForm(forms.Form):
    email = forms.EmailField(label="Email")
    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Пароль",
    )


class EditProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("name", "surname", "avatar", "about", "phone", "github_url")

    def clean_phone(self):
        phone = self.cleaned_data.get("phone")

        if not phone:
            return phone

        try:
            phone = normalize_phone(phone)
        except ValueError as e:
            raise forms.ValidationError(str(e))

        exists = User.objects.filter(phone=phone).exclude(id=self.instance.id).exists()

        if exists:
            raise forms.ValidationError("Такой номер телефона уже используется")

        return phone

    def clean_github_url(self):
        github_url = self.cleaned_data.get("github_url")

        try:
            return validate_github_url(github_url)
        except ValueError as e:
            raise forms.ValidationError(str(e))