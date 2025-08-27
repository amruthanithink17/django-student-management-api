from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "age", "course")  # columns in admin list
    search_fields = ("name", "email")  # search bar
    list_filter = ("course",)  # sidebar filter
