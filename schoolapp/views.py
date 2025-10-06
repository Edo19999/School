from django.shortcuts import render
from django.db.models import Count
from .models import Student, Teacher


def student_list(request):
    students = Student.objects.prefetch_related('teachers').all()
    return render(request, 'students.html', {'students': students})


def teacher_list(request):
    # Оптимизируем запросы: подтягиваем связанных студентов и считаем их количество
    teachers = (
        Teacher.objects
        .prefetch_related('students')
        .annotate(student_count=Count('students'))
        .all()
    )
    return render(request, 'teachers.html', {'teachers': teachers})
