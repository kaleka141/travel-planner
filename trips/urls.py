from django.urls import path

from . import views

app_name = "trips"

urlpatterns = [
    path("", views.trips, name="list"),
    path("create/", views.trip_create, name="create"),
    path("<int:trip_id>/", views.trip_detail, name="detail"),
    path("<int:trip_id>/edit/", views.trip_update, name="update"),
]
