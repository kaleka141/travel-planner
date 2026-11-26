-- =====================================================
-- TravelPlan: запросы проекта (ПР7), ≥10 шт.
-- =====================================================

-- 1. Список пользователей
SELECT id, name, email FROM users ORDER BY name;

-- 2. Список поездок с сортировкой по дате начала
SELECT id, title, destination, start_date, end_date
FROM trips ORDER BY start_date;

-- 3. Фильтрация: поездки по направлению (WHERE)
SELECT id, title, destination, start_date
FROM trips
WHERE destination LIKE '%Сочи%'
ORDER BY start_date;

-- 4. Фильтрация: поездки в будущем (WHERE с датой)
SELECT id, title, destination, start_date
FROM trips
WHERE start_date >= '2026-08-01'
ORDER BY start_date;

-- 5. JOIN: полная информация о мероприятиях
SELECT events.id, events.title, events.start_time,
       days.date AS day_date, trips.title AS trip_title
FROM events
JOIN days ON events.day_id = days.id
JOIN trips ON days.trip_id = trips.id
ORDER BY days.date, events.start_time;

-- 6. JOIN + WHERE: активные мероприятия конкретной поездки
SELECT events.title, days.date, events.start_time
FROM events
JOIN days ON events.day_id = days.id
WHERE days.trip_id = 1 AND events.is_cancelled = 0
ORDER BY days.date, events.start_time;

-- 7. Агрегация: количество поездок каждого пользователя
SELECT users.name AS user_name, COUNT(trips.id) AS trips_count
FROM users
LEFT JOIN trips ON trips.user_id = users.id
GROUP BY users.id, users.name
ORDER BY trips_count DESC;

-- 8. Агрегация + GROUP BY: активные мероприятия по поездкам
SELECT trips.title AS trip_title,
       COUNT(events.id) AS active_events
FROM trips
LEFT JOIN days ON days.trip_id = trips.id
LEFT JOIN events ON events.day_id = days.id
              AND events.is_cancelled = 0
GROUP BY trips.id, trips.title
ORDER BY active_events DESC;

-- 9. HAVING: поездки с количеством дней больше заданного
SELECT trips.title AS trip_title, COUNT(days.id) AS days_count
FROM trips
LEFT JOIN days ON days.trip_id = trips.id
GROUP BY trips.id, trips.title
HAVING COUNT(days.id) > 2
ORDER BY days_count DESC;

-- 10. Подзапрос NOT IN: свободные дни (без активных мероприятий)
SELECT days.id, days.date, trips.title AS trip_title
FROM days
JOIN trips ON days.trip_id = trips.id
WHERE days.id NOT IN (
    SELECT day_id FROM events WHERE is_cancelled = 0
)
ORDER BY days.date;

-- 11. MIN/MAX: границы периодов поездок
SELECT MIN(start_date) AS first_trip, MAX(end_date) AS last_trip
FROM trips;

-- 12. LIMIT/OFFSET: три ближайшие поездки
SELECT id, title, destination, start_date
FROM trips
WHERE start_date >= '2026-01-01'
ORDER BY start_date
LIMIT 3 OFFSET 0;
