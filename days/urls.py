from django.urls import path

from . import views

app_name = "days"

urlpatterns = [
    path("free/", views.FreeDaysView.as_view(), name="free"),
    path("<int:day_id>/", views.DayDetailView.as_view(), name="detail"),
]
