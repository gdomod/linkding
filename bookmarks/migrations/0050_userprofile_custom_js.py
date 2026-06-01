# Generated manually for custom_js fields

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("bookmarks", "0049_userprofile_legacy_search"),
    ]

    operations = [
        migrations.AddField(
            model_name="userprofile",
            name="custom_js",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="userprofile",
            name="custom_js_hash",
            field=models.CharField(blank=True, max_length=32),
        ),
    ]
