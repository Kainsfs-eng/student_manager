from django.shortcuts import render
from .models import Student
from django.db.models import Q


def student_list(request):
    query = request.GET.get("q")

    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(group__icontains=query) |
            Q(phone_number__icontains=query) |
            Q(email__icontains=query)
        )

    return render(
        request,
        "students/student_list.html",
        {
            "students": students,
            "query": query,
        }
    )