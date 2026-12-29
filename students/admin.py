from django.contrib import admin
from .models import Student, Subject, Mark

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("roll_number", "name", "email", "created_at")
    search_fields = ("name", "roll_number", "email")

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("name", "maximum_marks")
    search_fields = ("name",)

@admin.register(Mark)
class MarkAdmin(admin.ModelAdmin):
    list_display = ("student", "subject", "marks_obtained")
    list_filter = ("subject",)
    search_fields = ("student__name", "student__roll_number")
