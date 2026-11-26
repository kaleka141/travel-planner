from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TripForm
from .models import Trip


def trips(request):
    """Список поездок с поиском по названию и направлению."""
    trips_qs = (
        Trip.objects
        .select_related("user")
        .annotate(
            days_count=Count("days", distinct=True),
            events_count=Count(
                "days__events",
                filter=Q(days__events__is_cancelled=False),
                distinct=True,
            ),
        )
        .order_by("start_date", "id")
    )
    query = request.GET.get("q", "").strip()
    if query:
        trips_qs = trips_qs.filter(
            Q(title__icontains=query) | Q(destination__icontains=query)
        )
    return render(
        request,
        "trips/trip_list.html",
        {"trips": trips_qs, "query": query},
    )


def trip_detail(request, trip_id):
    """Карточка поездки со списком дней и количеством мероприятий."""
    trip = get_object_or_404(
        Trip.objects.select_related("user"),
        pk=trip_id,
    )
    days_list = (
        trip.days
        .annotate(
            events_count=Count(
                "events",
                filter=Q(events__is_cancelled=False),
            ),
        )
        .order_by("date", "id")
    )
    return render(
        request,
        "trips/trip_detail.html",
        {"trip": trip, "days": days_list},
    )


def trip_create(request):
    if request.method == "POST":
        form = TripForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("trips:list")
    else:
        form = TripForm()
    return render(request, "trips/trip_form.html", {"form": form})


def trip_update(request, trip_id):
    trip = get_object_or_404(Trip, pk=trip_id)
    if request.method == "POST":
        form = TripForm(request.POST, request.FILES, instance=trip)
        if form.is_valid():
            form.save()
            return redirect("trips:detail", trip_id=trip.pk)
    else:
        form = TripForm(instance=trip)
    return render(
        request,
        "trips/trip_form.html",
        {"form": form, "trip": trip},
    )
