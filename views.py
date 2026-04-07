from django.shortcuts import render, redirect
from .models import Student, Course
from django.db.models import Q
from django.http import JsonResponse


def student_list(request):
    query = request.GET.get('q')
    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query)
        )

    return render(request, 'students/student_list.html', {'students': students})


def add_student(request):
    courses = Course.objects.all()

    if request.method == "POST":
        Student.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            course_id=request.POST.get('course')
        )
        return redirect('student_list')

    
    return render(request, 'students/student_form.html', {'courses': courses})


def student_autocomplete(request):
    query = request.GET.get('q', '')
    students = Student.objects.filter(name__icontains=query)[:5]
    results = [student.name for student in students]
    return JsonResponse(results, safe=False)
