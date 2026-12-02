# TravelPlan — сервис хранения планов поездок

## Назначение

TravelPlan — веб-приложение для хранения планов поездок. Пользователь
создаёт поездку, распределяет её по дням и планирует мероприятия на каждый
день.

## Предметная область

Основные сущности:

- **User (пользователь)** — участник сервиса: имя, электронная почта;
- **Trip (поездка)** — принадлежит пользователю: название, направление,
  даты начала и окончания, описание, фото;
- **Day (день поездки)** — принадлежит поездке: дата, заметки;
- **Event (мероприятие)** — принадлежит дню: название, место, время начала,
  признак отмены.

Связи «многие к одному»: пользователь → поездки → дни → мероприятия.
Удаление пользователя, у которого есть поездки, запрещено (`PROTECT`);
удаление поездки/дня удаляет связанные дни/мероприятия (`CASCADE`).

Правило предметной области: в одно время не может быть двух активных
мероприятий одного дня; отменённое мероприятие время не занимает.

## Технологии

- Python 3, Django 5.2;
- SQLite (доступ через Django ORM);
- HTML / CSS / Bootstrap 5, JavaScript;
- Pillow (работа с изображениями);
- pytest, flake8.

## Модели данных (ПР9)

- `users.User` — поля: `name`, `email`;
- `trips.Trip` — поля: `user` (FK), `title`, `destination`,
  `start_date`, `end_date`, `description`, `image`;
- `days.Day` — поля: `trip` (FK), `date`, `notes`;
- `events.Event` — поля: `day` (FK), `title`, `place`, `start_time`,
  `is_cancelled`; метод `cancel()`; пользовательский менеджер
  `Event.objects.active() / cancelled()`.

## Административная панель (ПР10)

Модели зарегистрированы в Django Admin (`/admin/`):

- пользователи: поиск по имени и почте, сортировка;
- поездки: поиск (включая имя пользователя), фильтры, inline дней;
- дни: фильтр по дате, навигация по датам, inline мероприятий;
- мероприятия: поиск по названию/месту/поездке, фильтр по статусу и дате,
  оптимизация `list_select_related`, массовые действия
  «Отменить выбранные» / «Вернуть в активные».

## Формы (ПР11)

- `EventFilterForm` — фильтрация/поиск/сортировка списка мероприятий (GET);
- `EventForm` (ModelForm) — создание и редактирование мероприятия;
  проверка конфликта времени (активное мероприятие этого дня на то же время
  блокирует сохранение, редактируемое исключается через `exclude(pk=...)`);
- `TripForm` (ModelForm) — создание и редактирование поездки, загрузка
  фото (`request.FILES`, `enctype="multipart/form-data"`), проверка
  «дата окончания не раньше даты начала»;
- отмена мероприятия — POST-запрос с CSRF-токеном, статус меняется,
  запись не удаляется.

## Запуск проекта

```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt

python manage.py migrate       # создать таблицы ORM-базы db.sqlite3
python db/create_demo_source_db.py   # демо-БД ПР7 (если нет своей)
python db/import_sqlite_to_orm.py    # перенос данных из БД ПР7
python manage.py createsuperuser     # вход в /admin/
python manage.py runserver
```

Открыть: http://127.0.0.1:8000/

> Если у вас уже есть своя база из ПР7 — положите её файл в
> `data/travel_planner.sqlite` (таблицы `users`, `trips`, `days`, `events`)
> и запустите только `python db/import_sqlite_to_orm.py`.

## Этапы развития проекта

Проект развивается сквозным образом; каждая практическая работа
добавляет технологии, сохраняя предыдущие слои:

| ПР | Слой | Что в репозитории |
|----|------|-------------------|
| ПР1–ПР3 | Консольное приложение на Python (ООП) | `main.py`, пакет `models/` (классы User, Trip, Day, Event), `storage.py` (JSON), `utils.py`, `tests/test_console_models.py` |
| ПР5–ПР6 | Веб-интерфейс Django | `tripplanner/`, приложения `homepage`, `users`, `trips`, `days`, `events`, шаблоны, статика |
| ПР7 | Реляционная база SQLite + SQL | `db/database.py`, `db/import_json.py`, `sql/schema.sql`, `sql/queries.sql` |
| ПР9 | Переход на Django ORM | модели в `*/models.py`, миграции, `db/import_sqlite_to_orm.py` |
| ПР10 | Административная панель | `*/admin.py` |
| ПР11 | Формы Django | `*/forms.py`, представления создания/редактирования/отмены |
| ПР13 | Классовые представления (CBV) | `TemplateView`, `ListView` (пагинация, `{% querystring %}`), `DetailView`, `CreateView`, `UpdateView`; примесь `mixins.DataMixin` |
| ПР14 | Пользователи и доступ | `users.User` на основе `AbstractUser`, регистрация, профиль, вход/выход, смена и восстановление пароля (файловый почтовый бэкенд, `sent_emails/`), `LoginRequiredMixin`, проверка владельца, группа «Менеджеры» и пользовательское разрешение `can_view_all_trips` |

## Учётные записи для проверки (ПР14)

- `admin` / `admin123` — суперпользователь (админка);
- `ivan` / `travel123` — демо-пользователь (поездка «Париж»);
- `anna` / `travel123` — демо-пользователь (поездка «Токио»);
- `olga` / `travel123` — демо-пользователь (поездка «Казань»);
- `manager` / `manager123` — входит в группу «Менеджеры»
  (разрешение `trips.can_view_all_trips` — видит все поездки).

Письма (восстановление пароля) складываются в каталог `sent_emails/`
(файловый почтовый бэкенд), он исключён из Git.

## Консольная версия (ПР1–ПР3)

Запуск: `python main.py`

Меню: просмотр/поиск поездок, пользователи, дни поездки, свободные дни,
планирование и отмена мероприятий. Данные — в JSON-файлах каталога
`data/`, между запусками сохраняются. Объектная модель: `models/users.py`,
`models/trips.py`, `models/days.py`, `models/events.py`.

## Слой базы данных (ПР7)

```bash
python -m db.import_json    # JSON -> data/travel_planner.sqlite
```

Схема — `sql/schema.sql` (таблицы users, trips, days, events, внешние
ключи), проверенные запросы — `sql/queries.sql` (≥10, включая WHERE,
JOIN, GROUP BY, HAVING, LIMIT/OFFSET).

## Проверки


```bash
python manage.py check
python manage.py showmigrations
pytest -v
flake8 .
```

## Структура проекта

```text
travel_planner/
├── manage.py
├── requirements.txt
├── README.md
├── tripplanner/          # настройки проекта (settings, urls)
├── homepage/             # главная страница, статика (css/js)
├── users/                # модель User: список, карточка
├── trips/                # модель Trip: список, карточка, создание/редактирование
├── days/                 # модель Day: карточка дня, свободные дни
├── events/               # модель Event: список+фильтры+пагинация,
│                         # карточка, статистика, создание/редактирование/отмена
├── templates/            # base.html, includes/navigation.html
├── db/                   # database.py, import_sqlite_to_orm.py, ...
├── sql/                  # schema.sql, queries.sql (материалы ПР7)
├── media/                # загруженные фото поездок
└── tests/                # pytest
```

## План развития

- регистрация и аутентификация пользователей (ПР11+ по программе курса);
- REST API; тестирование; контейнеризация; CI/CD.
