import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="Bolim",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("nomi", models.CharField(max_length=100)),
            ],
            options={
                "verbose_name_plural": "Bo'limlar",
            },
        ),
        migrations.CreateModel(
            name="Teg",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("nomi", models.CharField(max_length=50)),
            ],
            options={
                "verbose_name_plural": "Teglar",
            },
        ),
        migrations.CreateModel(
            name="Post",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("sarlavhasi", models.CharField(max_length=200)),
                ("matni", models.TextField()),
                (
                    "rasm",
                    models.ImageField(blank=True, null=True, upload_to="postlar/"),
                ),
                ("tasdiqlangan", models.BooleanField(default=False)),
                ("korilgan_soni", models.IntegerField(default=0)),
                ("yaratilgan_vaqti", models.DateTimeField(auto_now_add=True)),
                ("yangilangan_vaqti", models.DateTimeField(auto_now=True)),
                (
                    "bolimi",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE, to="blog.bolim"
                    ),
                ),
                (
                    "muallif",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
                ("teglari", models.ManyToManyField(blank=True, to="blog.teg")),
            ],
            options={
                "verbose_name_plural": "Postlar",
                "ordering": ["-yaratilgan_vaqti"],
            },
        ),
        migrations.CreateModel(
            name="Izoh",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("matni", models.TextField()),
                ("yaratilgan_vaqti", models.DateTimeField(auto_now_add=True)),
                (
                    "foydalanuvchi",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
                (
                    "post",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="izohlar",
                        to="blog.post",
                    ),
                ),
            ],
            options={
                "verbose_name_plural": "Izohlar",
                "ordering": ["yaratilgan_vaqti"],
            },
        ),
    ]
