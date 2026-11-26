import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        ("days", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="Event",
            fields=[
                ("id", models.BigAutoField(
                    auto_created=True, primary_key=True,
                    serialize=False, verbose_name="ID")),
                ("title", models.CharField(
                    max_length=200,
                    verbose_name="Название мероприятия")),
                ("place", models.CharField(
                    blank=True, max_length=200, verbose_name="Место")),
                ("start_time", models.TimeField(
                    verbose_name="Время начала")),
                ("is_cancelled", models.BooleanField(
                    default=False, verbose_name="Отменено")),
                ("day", models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name="events", to="days.day",
                    verbose_name="День")),
            ],
            options={
                "verbose_name": "Мероприятие",
                "verbose_name_plural": "Мероприятия",
                "ordering": ["day__date", "start_time", "pk"],
            },
        ),
    ]
