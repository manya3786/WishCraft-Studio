from django.contrib import admin
from .models import Greeting, Memory
class MemoryInline(admin.TabularInline):
    model = Memory
    extra = 0
@admin.register(Greeting)
class GreetingAdmin(admin.ModelAdmin):
    list_display = ("title", "recipient_name", "occasion", "created_at")
    prepopulated_fields = {}
    inlines = [MemoryInline]
admin.site.register(Memory)
