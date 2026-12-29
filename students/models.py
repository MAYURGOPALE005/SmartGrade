from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=30, unique=True)
    email = models.EmailField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["roll_number"]

    def __str__(self):
        return f"{self.roll_number} - {self.name}"


class Subject(models.Model):
    name = models.CharField(max_length=80, unique=True)
    maximum_marks = models.PositiveSmallIntegerField(
        default=100, validators=[MinValueValidator(1), MaxValueValidator(1000)]
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Mark(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="marks")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="marks")
    marks_obtained = models.DecimalField(
        max_digits=6, decimal_places=2, validators=[MinValueValidator(0)]
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["student", "subject"], name="unique_student_subject_mark")
        ]
        ordering = ["subject__name"]

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.subject_id and self.marks_obtained is not None:
            maximum = self.subject.maximum_marks
            if self.marks_obtained > maximum:
                raise ValidationError({"marks_obtained": f"Marks cannot exceed {maximum}."})

    def __str__(self):
        return f"{self.student} / {self.subject}: {self.marks_obtained}"
