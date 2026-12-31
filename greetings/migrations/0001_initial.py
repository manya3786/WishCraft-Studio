import django.db.models.deletion
from django.db import migrations, models
class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name="Greeting", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=120)),
            ("recipient_name", models.CharField(max_length=100)),
            ("occasion", models.CharField(choices=[("birthday","Birthday"),("anniversary","Anniversary"),("wedding","Wedding"),("new-year","New Year"),("love","Love / Memories"),("custom","Custom")], default="birthday", max_length=20)),
            ("intro", models.CharField(blank=True, max_length=220)),
            ("message", models.TextField()),
            ("letter", models.TextField(blank=True)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("slug", models.SlugField(blank=True, max_length=150, unique=True)),
            ("music", models.FileField(blank=True, upload_to="music/")),
            ("qr_code", models.ImageField(blank=True, upload_to="qr/")),
        ]),
        migrations.CreateModel(name="Memory", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("caption", models.CharField(blank=True, max_length=160)),
            ("file", models.FileField(upload_to="memories/")),
            ("uploaded_at", models.DateTimeField(auto_now_add=True)),
            ("greeting", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="memories", to="greetings.greeting")),
        ]),
    ]
