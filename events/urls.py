from django.urls import path

from . import views

app_name = "events"

urlpatterns = [
    path("", views.EventListView.as_view(), name="list"),
    path("statistics/", views.statistics, name="statistics"),
    path("create/", views.EventCreateView.as_view(), name="create"),
    path("<int:event_id>/", views.EventDetailView.as_view(), name="detail"),
    path("<int:event_id>/edit/", views.EventUpdateView.as_view(),
         name="update"),
    path("<int:event_id>/cancel/", views.event_cancel, name="cancel"),
]
