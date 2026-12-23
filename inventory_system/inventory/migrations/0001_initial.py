import django.core.validators
from django.db import migrations, models


def seed(apps, schema_editor):
    Product = apps.get_model("inventory", "Product")
    for name, category, qty, price in [
        ("Wireless Mouse", "Electronics", 45, 1200),
        ("Office Chair", "Furniture", 7, 14500),
        ("A4 Paper Ream", "Stationery", 0, 1100),
        ("Laptop Stand", "Accessories", 18, 2500),
    ]:
        Product.objects.create(name=name, category=category, quantity=qty, unit_price=price)


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Product",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100, verbose_name="Product name")),
                ("category", models.CharField(max_length=30, choices=[(c, c) for c in ("Electronics", "Furniture", "Stationery", "Accessories")])),
                ("quantity", models.PositiveIntegerField()),
                ("unit_price", models.DecimalField(max_digits=10, decimal_places=2, validators=[django.core.validators.MinValueValidator(0)])),
                ("description", models.TextField(blank=True)),
            ],
            options={"ordering": ["id"]},
        ),
        migrations.RunPython(seed, migrations.RunPython.noop),
    ]
