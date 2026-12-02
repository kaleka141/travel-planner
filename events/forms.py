from django import forms

from days.models import Day
from trips.models import Trip

from .models import Event


class EventFilterForm(forms.Form):
    """Форма фильтрации и сортировки списка мероприятий."""

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        # Авторизованному пользователю доступны в фильтрах
        # только его собственные поездки (ПР14).
        if user is not None and user.is_authenticated:
            self.fields["trip"].queryset = Trip.objects.filter(
                user=user,
            ).order_by("start_date")
            self.fields["day"].queryset = Day.objects.filter(
                trip__user=user,
            ).select_related("trip").order_by("date")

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

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        # Авторизованному пользователю доступны только дни
        # его собственных поездок (ПР14).
        if user is not None and user.is_authenticated:
            self.fields["day"].queryset = Day.objects.filter(
                trip__user=user,
            ).select_related("trip").order_by("date")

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
