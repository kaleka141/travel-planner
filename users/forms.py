from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


class UserRegistrationForm(UserCreationForm):
    """Регистрация пользователя (ПР14).

    Наследует UserCreationForm: проверка совпадения паролей
    и валидация пароля выполняются встроенными средствами Django.
    """

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "name", "email")
        labels = {
            "username": "Логин",
            "name": "Имя для отображения",
            "email": "Электронная почта",
        }
        widgets = {
            "username": forms.TextInput(attrs={"class": "form-control"}),
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
        }


class ProfileForm(forms.ModelForm):
    """Редактирование профиля: имя для отображения и почта.

    Логин (username) не редактируется — в форму не включён.
    """

    class Meta:
        model = User
        fields = ("name", "email")
        labels = {
            "name": "Имя для отображения",
            "email": "Электронная почта",
        }
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
        }
