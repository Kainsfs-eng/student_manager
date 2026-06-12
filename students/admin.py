from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "group", "phone_number", "email", "created_at")
    search_fields = ("first_name", "last_name", "group", "phone_number", "email")
    list_filter = ("group", "created_at")