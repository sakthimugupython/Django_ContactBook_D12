from django.contrib import admin
from .models import Contact


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "phone", "owner", "created_at")
    search_fields = ("name", "email", "phone", "owner__username")
    list_filter = ("created_at",)
