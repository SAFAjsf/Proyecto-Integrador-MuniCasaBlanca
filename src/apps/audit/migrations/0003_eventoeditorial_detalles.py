from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("audit", "0002_alter_eventoeditorial_accion"),
    ]

    operations = [
        migrations.AddField(
            model_name="eventoeditorial",
            name="detalles",
            field=models.JSONField(blank=True, default=dict),
        ),
    ]
