import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        ("trips", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="Day",
            fields=[
                ("id", models.BigAutoField(
                    auto_created=True, primary_key=True,
                    serialize=False, verbose_name="ID")),
                ("date", models.DateField(verbose_name="Дата дня")),
                ("notes", models.TextField(
                    blank=True, verbose_name="Заметки")),
                ("trip", models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name="days", to="trips.trip",
                    verbose_name="Поездка")),
            ],
            options={
                "verbose_name": "День поездки",
                "verbose_name_plural": "Дни поездок",
                "ordering": ["date", "pk"],
            },
        ),
    ]
