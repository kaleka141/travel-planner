import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        ("users", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="Trip",
            fields=[
                ("id", models.BigAutoField(
                    auto_created=True, primary_key=True,
                    serialize=False, verbose_name="ID")),
                ("title", models.CharField(
                    max_length=200, verbose_name="Название поездки")),
                ("destination", models.CharField(
                    max_length=200, verbose_name="Направление")),
                ("start_date", models.DateField(verbose_name="Дата начала")),
                ("end_date", models.DateField(verbose_name="Дата окончания")),
                ("description", models.TextField(
                    blank=True, verbose_name="Описание")),
                ("image", models.ImageField(
                    blank=True, null=True, upload_to="trips/",
                    verbose_name="Фото")),
                ("user", models.ForeignKey(
                    on_delete=django.db.models.deletion.PROTECT,
                    related_name="trips", to="users.user",
                    verbose_name="Пользователь")),
            ],
            options={
                "verbose_name": "Поездка",
                "verbose_name_plural": "Поездки",
                "ordering": ["start_date", "pk"],
            },
        ),
    ]
