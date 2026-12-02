from django.urls import path

from . import views

app_name = "trips"

urlpatterns = [
    path("", views.TripListView.as_view(), name="list"),
    path("create/", views.TripCreateView.as_view(), name="create"),
    path("<int:trip_id>/", views.TripDetailView.as_view(), name="detail"),
    path("<int:trip_id>/edit/", views.TripUpdateView.as_view(), name="update"),
]
