from django import forms
from .models import Student, Subject, Mark

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "roll_number", "email"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Student full name"}),
            "roll_number": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. SG001"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "student@example.com"}),
        }

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ["name", "maximum_marks"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Subject name"}),
            "maximum_marks": forms.NumberInput(attrs={"class": "form-control", "min": "1"}),
        }

class MarkForm(forms.ModelForm):
    class Meta:
        model = Mark
        fields = ["student", "subject", "marks_obtained"]
        widgets = {
            "student": forms.Select(attrs={"class": "form-select"}),
            "subject": forms.Select(attrs={"class": "form-select"}),
            "marks_obtained": forms.NumberInput(attrs={"class": "form-control", "min": "0", "step": "0.01"}),
        }

    def clean(self):
        cleaned = super().clean()
        subject = cleaned.get("subject")
        marks = cleaned.get("marks_obtained")
        if subject and marks is not None and marks > subject.maximum_marks:
            self.add_error("marks_obtained", f"Marks cannot exceed {subject.maximum_marks}.")
        return cleaned
