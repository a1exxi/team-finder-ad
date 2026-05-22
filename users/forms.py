from django import forms
from .models import User
from .utils import normalize_phone, validate_github_url


class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Пароль",
        min_length=8,
    )

    class Meta:
        model = User
        fields = ("name", "surname", "email", "password")

    def clean_password(self):
        data = self.cleaned_data.get("password")
        if len(data) < 8:
            raise forms.ValidationError("Пароль должен содержать минимум 8 символов")
        return data

    def _create_user(self):
        return User.objects.create_user(
            email=self.cleaned_data["email"],
            name=self.cleaned_data["name"],
            surname=self.cleaned_data["surname"],
            password=self.cleaned_data["password"],
        )

    def save(self, commit=True):
        if commit:
            return self._create_user()
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        return user


class LoginForm(forms.Form):
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={"placeholder": "your@email.com"}),
    )
    password = forms.CharField(
        label="Пароль",
        widget=forms.PasswordInput(attrs={"placeholder": "••••••••"}),
    )

    def clean_email(self):
        return self.cleaned_data.get("email", "").lower().strip()


class EditProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("name", "surname", "avatar", "about", "phone", "github_url")

    def clean(self):
        cleaned_data = super().clean()

        phone = cleaned_data.get("phone")
        if phone:
            try:
                phone = normalize_phone(phone)
            except ValueError as e:
                raise forms.ValidationError({"phone": str(e)})
            exists = User.objects.filter(phone=phone).exclude(id=self.instance.id).exists()
            if exists:
                raise forms.ValidationError({"phone": "Такой номер телефона уже используется"})
            cleaned_data["phone"] = phone

        github_url = cleaned_data.get("github_url")
        if github_url:
            try:
                validate_github_url(github_url)
            except ValueError as e:
                raise forms.ValidationError({"github_url": str(e)})

        return cleaned_data