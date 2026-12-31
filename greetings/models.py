import uuid
from django.db import models
from django.utils.text import slugify

class Greeting(models.Model):
    OCCASIONS = [
        ("birthday", "Birthday"), ("anniversary", "Anniversary"),
        ("wedding", "Wedding"), ("new-year", "New Year"),
        ("love", "Love / Memories"), ("custom", "Custom"),
    ]
    title = models.CharField(max_length=120)
    recipient_name = models.CharField(max_length=100)
    occasion = models.CharField(max_length=20, choices=OCCASIONS, default="birthday")
    intro = models.CharField(max_length=220, blank=True)
    message = models.TextField()
    letter = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    slug = models.SlugField(unique=True, max_length=150, blank=True)
    music = models.FileField(upload_to="music/", blank=True)
    qr_code = models.ImageField(upload_to="qr/", blank=True)
    password_hash = models.CharField(max_length=128, blank=True)

    @property
    def is_password_protected(self):
        return bool(self.password_hash)

    def set_access_password(self, raw_password):
        from django.contrib.auth.hashers import make_password
        self.password_hash = make_password(raw_password) if raw_password else ""

    def check_access_password(self, raw_password):
        from django.contrib.auth.hashers import check_password
        return check_password(raw_password, self.password_hash)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = f"{slugify(self.title)[:80] or 'greeting'}-{uuid.uuid4().hex[:7]}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} for {self.recipient_name}"

class Memory(models.Model):
    greeting = models.ForeignKey(Greeting, related_name="memories", on_delete=models.CASCADE)
    caption = models.CharField(max_length=160, blank=True)
    file = models.FileField(upload_to="memories/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def is_video(self):
        return self.file.name.lower().endswith((".mp4", ".webm", ".mov"))
