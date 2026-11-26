from django.urls import path

from . import views

app_name = "days"

urlpatterns = [
    path("free/", views.free_days, name="free"),
    path("<int:day_id>/", views.day_detail, name="detail"),
]
