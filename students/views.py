from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Count
from .forms import StudentForm, SubjectForm, MarkForm
from .models import Student, Subject, Mark
from .services import calculate_result

def dashboard(request):
    context = {
        "student_count": Student.objects.count(),
        "subject_count": Subject.objects.count(),
        "mark_count": Mark.objects.count(),
        "recent_students": Student.objects.order_by("-created_at")[:5],
    }
    return render(request, "students/dashboard.html", context)

def student_list(request):
    students = Student.objects.annotate(mark_count=Count("marks"))
    return render(request, "students/student_list.html", {"students": students})

def student_create(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student added successfully.")
        return redirect("student_list")
    return render(request, "students/student_form.html", {"form": form, "heading": "Add student"})

def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student updated successfully.")
        return redirect("student_list")
    return render(request, "students/student_form.html", {"form": form, "heading": "Edit student"})

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Student and associated marks deleted.")
        return redirect("student_list")
    return render(request, "students/confirm_delete.html", {"object": student, "kind": "student"})

def subject_list(request):
    return render(request, "students/subject_list.html", {"subjects": Subject.objects.all()})

def subject_create(request):
    form = SubjectForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Subject added successfully.")
        return redirect("subject_list")
    return render(request, "students/subject_form.html", {"form": form, "heading": "Add subject"})

def subject_delete(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == "POST":
        subject.delete()
        messages.success(request, "Subject and associated marks deleted.")
        return redirect("subject_list")
    return render(request, "students/confirm_delete.html", {"object": subject, "kind": "subject"})

def mark_create(request):
    form = MarkForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        mark, _created = Mark.objects.update_or_create(
            student=form.cleaned_data["student"],
            subject=form.cleaned_data["subject"],
            defaults={"marks_obtained": form.cleaned_data["marks_obtained"]},
        )
        messages.success(request, "Marks saved successfully.")
        return redirect("student_result", pk=mark.student_id)
    return render(request, "students/marks_form.html", {"form": form})

def student_result(request, pk):
    student = get_object_or_404(Student, pk=pk)
    marks = list(student.marks.select_related("subject").all())
    result = calculate_result(marks)
    return render(request, "students/result.html", {"student": student, "marks": marks, "result": result})
