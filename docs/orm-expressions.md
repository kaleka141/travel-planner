# ORM-запросы проекта (ПР9) — не менее 15 различных выражений

| № | Выражение | Где используется | Приём |
|---|-----------|------------------|-------|
| 1 | `Trip.objects.select_related("user")` | trips/views.py `trips()` | базовое получение + оптимизация связи |
| 2 | `Trip.objects.get(pk=...)` (через `get_object_or_404`) | карточки объектов | получение одного объекта |
| 3 | `.annotate(days_count=Count("days", distinct=True))` | список поездок | агрегирование |
| 4 | `.annotate(events_count=Count("events", filter=Q(events__is_cancelled=False), distinct=True))` | список поездок | условная агрегация (Q) |
| 5 | `.filter(Q(title__icontains=q) \| Q(destination__icontains=q))` | поиск поездок | поиск по нескольким полям |
| 6 | `User.objects.annotate(trips_count=Count("trips"))` | список пользователей | annotate + обратная связь |
| 7 | `trip.days.annotate(events_count=Count("events", filter=Q(...)))` | карточка поездки | агрегация по связанным объектам |
| 8 | `Day.objects.select_related("trip").exclude(pk__in=Event.objects.active().values_list("day_id", flat=True))` | свободные дни | exclude + подзапрос values_list |
| 9 | `Event.objects.active()` (кастомный QuerySet) | вся бизнес-логика | пользовательский менеджер |
| 10 | `.filter(day__trip_id=trip_id)` | фильтр списка мероприятий | фильтрация по полю связанной модели |
| 11 | `.filter(day_id=day_id)` | фильтр списка | фильтрация по FK |
| 12 | `.filter(Q(title__icontains=query) \| Q(place__icontains=query))` | фильтр списка | поиск по строковым полям |
| 13 | `.annotate(trip_title=F("day__trip__title"), day_date=F("day__date"))` | список мероприятий | annotate + F() по связям |
| 14 | `.order_by(sort_fields.get(sort, "day__date"), "start_time", "id")` | сортировка | выбор поля из белого списка |
| 15 | `.values("id", "title", "place", "start_time", "trip_title", "day_date")` | список мероприятий | сокращённый набор полей |
| 16 | `Trip.objects.annotate(events_count=Count(...)).values("trip_title", "events_count").order_by("-events_count")` | статистика | группировка с сохранением пустых (от Trip) |
| 17 | `Event.objects.active().count()` | статистика | агрегатный итог |
| 18 | `Event.objects.select_related("day__trip__user")` | карточка мероприятия | оптимизация цепочки связей |
| 19 | `Event.objects.active().filter(day=day, start_time=start_time).exists()` | создание мероприятия | проверка бизнес-правила |
| 20 | `.active().filter(...).exclude(pk=event.pk).exists()` | редактирование | исключение самого себя из проверки |
| 21 | `Paginator(events_qs, 5)` + `get_page()` | список мероприятий | пагинация |
| 22 | `event.cancel()` → `save(update_fields=["is_cancelled"])` | отмена | изменение объекта, частичное сохранение |

Категории по методичке: базовое получение (1–2), фильтрация (3–4, 10–12, 20),
поиск (5, 12), сортировка (14, 16), работа со связями (1, 13, 18),
агрегирование/аннотирование (3–4, 6–7, 16–17), пагинация (21).
