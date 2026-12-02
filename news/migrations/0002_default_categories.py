from django.db import migrations


def create_default_categories(apps, schema_editor):
    Category = apps.get_model('news', 'Category')
    for name, slug in [
        ('Еуропа футболы', 'europa-futboly'),
        ('Чемпиондар лигасы', 'chempiondar-ligasy'),
        ('Қазақстан футболы', 'qazaqstan-futboly'),
        ('Трансферлер', 'transferler'),
    ]:
        Category.objects.get_or_create(slug=slug, defaults={'name': name})


class Migration(migrations.Migration):
    dependencies = [('news', '0001_initial')]
    operations = [migrations.RunPython(create_default_categories, migrations.RunPython.noop)]
