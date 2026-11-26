from django import forms

from .models import Trip


class TripForm(forms.ModelForm):
    """Форма создания и редактирования поездки."""

    class Meta:
        model = Trip
        fields = [
            "user",
            "title",
            "destination",
            "start_date",
            "end_date",
            "description",
            "image",
        ]
        labels = {
            "user": "Пользователь",
            "title": "Название поездки",
            "destination": "Направление",
            "start_date": "Дата начала",
            "end_date": "Дата окончания",
            "description": "Описание",
            "image": "Фото",
        }
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "destination": forms.TextInput(attrs={"class": "form-control"}),
            "start_date": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}),
            "end_date": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}),
            "description": forms.Textarea(
                attrs={"class": "form-control", "rows": 4}),
            "user": forms.Select(attrs={"class": "form-select"}),
        }

    def clean(self):
        """Дата окончания не может быть раньше даты начала."""
        cleaned_data = super().clean()
        start_date = cleaned_data.get("start_date")
        end_date = cleaned_data.get("end_date")
        if start_date and end_date and end_date < start_date:
            raise forms.ValidationError(
                "Дата окончания не может быть раньше даты начала."
            )
        return cleaned_data
