"""Создание группы «Менеджеры» с разрешениями (ПР14).

Управление правами из кода: группа и набор разрешений
(включая пользовательское can_view_all_trips) создаются
миграцией, а не через интерфейс.
"""
from django.db import migrations


def create_managers_group(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    ContentType = apps.get_model("contenttypes", "ContentType")
    Trip = apps.get_model("trips", "Trip")

    # Пользовательское разрешение создаём прямо из кода миграции:
    # стандартные разрешения Meta появляются только после post_migrate,
    # поэтому на свежей базе их ещё нет на момент выполнения миграции.
    trip_ct = ContentType.objects.get_for_model(Trip)
    custom_permission, _ = Permission.objects.get_or_create(
        codename="can_view_all_trips",
        content_type=trip_ct,
        defaults={"name": "Может видеть поездки всех пользователей"},
    )

    group, _ = Group.objects.get_or_create(name="Менеджеры")
    group.permissions.add(custom_permission)
    # Стандартные разрешения (если уже созданы) — дополнительно.
    standard = Permission.objects.filter(
        codename__in=["add_trip", "change_trip", "add_event", "change_event"],
        content_type__app_label__in=["trips", "events"],
    )
    group.permissions.add(*standard)


def remove_managers_group(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Group.objects.filter(name="Менеджеры").delete()


class Migration(migrations.Migration):

    dependencies = [
        ("auth", "0012_alter_user_first_name_max_length"),
        ("users", "0001_initial"),
        ("trips", "0002_alter_trip_options"),
    ]

    operations = [
        migrations.RunPython(create_managers_group, remove_managers_group),
    ]
