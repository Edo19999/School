from django.contrib import admin
from .models import Teacher, Student

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'subject')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'teachers_list')

    def teachers_list(self, obj):
        return ", ".join(t.name for t in obj.teachers.all())
    teachers_list.short_description = 'Учителя'
