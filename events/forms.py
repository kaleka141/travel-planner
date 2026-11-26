from django import forms

from days.models import Day
from trips.models import Trip

from .models import Event


class EventFilterForm(forms.Form):
    """Форма фильтрации и сортировки списка мероприятий."""

    trip = forms.ModelChoiceField(
        queryset=Trip.objects.order_by("start_date"),
        required=False,
        label="Поездка",
        empty_label="Все поездки",
    )
    day = forms.ModelChoiceField(
        queryset=Day.objects.select_related("trip").order_by("date"),
        required=False,
        label="День",
        empty_label="Все дни",
    )
    query = forms.CharField(
        required=False,
        label="Поиск",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Название или место",
            }
        ),
    )
    sort = forms.ChoiceField(
        required=False,
        label="Сортировка",
        choices=[
            ("date", "По дате"),
            ("trip", "По поездке"),
            ("title", "По названию"),
        ],
    )


class EventForm(forms.ModelForm):
    """Форма создания и редактирования мероприятия."""

    class Meta:
        model = Event
        fields = ["day", "title", "place", "start_time"]
        labels = {
            "day": "День",
            "title": "Название мероприятия",
            "place": "Место",
            "start_time": "Время начала",
        }
        widgets = {
            "day": forms.Select(attrs={"class": "form-select"}),
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "place": forms.TextInput(attrs={"class": "form-control"}),
            "start_time": forms.TimeInput(
                attrs={"type": "time", "class": "form-control"}),
        }

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        if not title:
            raise forms.ValidationError(
                "Название не должно быть пустым."
            )
        return title
