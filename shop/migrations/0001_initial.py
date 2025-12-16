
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
            name="ContactMessage",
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
                ("name", models.CharField(max_length=100)),
                ("email", models.EmailField(max_length=254)),
                ("subject", models.CharField(blank=True, max_length=150)),
                ("message", models.TextField()),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
        ),
        migrations.CreateModel(
            name="Product",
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
                ("name", models.CharField(max_length=100)),
                ("description", models.TextField(blank=True)),
                ("price", models.DecimalField(decimal_places=2, max_digits=8)),
                (
                    "old_price",
                    models.DecimalField(
                        blank=True, decimal_places=2, max_digits=8, null=True
                    ),
                ),
                ("image", models.ImageField(upload_to="products/")),
                ("is_popular", models.BooleanField(default=False)),
                ("campaign", models.CharField(blank=True, max_length=100)),
                (
                    "category",
                    models.CharField(
                        choices=[
                            ("Giyim & Moda", "Giyim & Moda"),
                            ("Elektronik", "Elektronik"),
                            ("Ev & Yaşam", "Ev & Yaşam"),
                            ("Kozmetik & Kişisel Bakım", "Kozmetik & Kişisel Bakım"),
                            ("Ayakkabı", "Ayakkabı"),
                            ("Spor & Outdoor", "Spor & Outdoor"),
                            ("Aksesuar", "Aksesuar"),
                        ],
                        max_length=50,
                    ),
                ),
                (
                    "sub_category",
                    models.CharField(
                        blank=True,
                        choices=[
                            ("Tişört", "Tişört"),
                            ("Pantolon", "Pantolon"),
                            ("Telefon", "Telefon"),
                            ("Bilgisayar", "Bilgisayar"),
                            ("Ruj", "Ruj"),
                            ("Sneaker", "Sneaker"),
                            ("Saat", "Saat"),
                            ("Mouse", "Mouse"),
                            ("Kulaklık", "Kulaklık"),
                            ("Elbise", "Elbise"),
                        ],
                        max_length=50,
                    ),
                ),
                ("brand", models.CharField(max_length=50)),
                ("rating", models.FloatField(default=0)),
                ("reviews", models.IntegerField(default=0)),
                ("free_shipping", models.BooleanField(default=False)),
                (
                    "gender",
                    models.CharField(
                        blank=True,
                        choices=[
                            ("Unisex", "Unisex"),
                            ("Kadın", "Kadın"),
                            ("Erkek", "Erkek"),
                        ],
                        max_length=10,
                    ),
                ),
                (
                    "color",
                    models.CharField(
                        blank=True,
                        choices=[
                            ("Siyah", "Siyah"),
                            ("Beyaz", "Beyaz"),
                            ("Mavi", "Mavi"),
                            ("Kırmızı", "Kırmızı"),
                            ("Yeşil", "Yeşil"),
                        ],
                        max_length=20,
                    ),
                ),
                ("tag", models.CharField(blank=True, max_length=50)),
                ("specs", models.TextField(blank=True)),
            ],
        ),
        migrations.CreateModel(
            name="Address",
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
                ("label", models.CharField(max_length=50)),
                ("full_address", models.TextField()),
                ("is_default", models.BooleanField(default=False)),
                (
                    "user",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="addresses",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
        ),
        migrations.CreateModel(
            name="Order",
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
                ("order_id", models.CharField(max_length=20)),
                ("date", models.DateTimeField(auto_now_add=True)),
                ("address", models.TextField()),
                ("total", models.FloatField()),
                ("installment", models.IntegerField(default=1)),
                ("bank_name", models.CharField(blank=True, max_length=100)),
                ("note", models.TextField(blank=True)),
                (
                    "user",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
        ),
        migrations.CreateModel(
            name="OrderItem",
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
                ("product_name", models.CharField(max_length=255)),
                ("quantity", models.IntegerField()),
                ("price", models.FloatField()),
                ("image", models.URLField(blank=True)),
                (
                    "order",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="items",
                        to="shop.order",
                    ),
                ),
            ],
        ),
        migrations.CreateModel(
            name="ProductVariant",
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
                (
                    "size",
                    models.CharField(
                        choices=[
                            ("STD", "STD"),
                            ("XS", "XS"),
                            ("S", "S"),
                            ("M", "M"),
                            ("L", "L"),
                            ("XL", "XL"),
                            ("36", "36"),
                            ("37", "37"),
                            ("38", "38"),
                            ("39", "39"),
                            ("40", "40"),
                            ("41", "41"),
                            ("42", "42"),
                            ("43", "43"),
                            ("44", "44"),
                            ("45", "45"),
                        ],
                        max_length=10,
                    ),
                ),
                ("stock", models.PositiveIntegerField(default=0)),
                (
                    "product",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="variants",
                        to="shop.product",
                    ),
                ),
            ],
        ),
        migrations.CreateModel(
            name="UserProfile",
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
                ("phone", models.CharField(blank=True, max_length=20)),
                (
                    "user",
                    models.OneToOneField(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="profile",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
        ),
    ]
