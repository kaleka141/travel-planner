from django.urls import path

from . import views

app_name = "events"

urlpatterns = [
    path("", views.event_list, name="list"),
    path("statistics/", views.statistics, name="statistics"),
    path("create/", views.event_create, name="create"),
    path("<int:event_id>/", views.event_detail, name="detail"),
    path("<int:event_id>/edit/", views.event_update, name="update"),
    path("<int:event_id>/cancel/", views.event_cancel, name="cancel"),
]
