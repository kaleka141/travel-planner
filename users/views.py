from django.db.models import Count
from django.shortcuts import get_object_or_404, render

from .models import User


def user_list(request):
    users = User.objects.annotate(trips_count=Count("trips")).order_by("name")
    return render(request, "users/user_list.html", {"users": users})


def user_detail(request, user_id):
    user = get_object_or_404(
        User.objects.annotate(trips_count=Count("trips")),
        pk=user_id,
    )
    trips = user.trips.order_by("start_date")
    return render(
        request,
        "users/user_detail.html",
        {"user": user, "trips": trips},
    )
