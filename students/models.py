from django.db import models
from django.db import transaction
from django.contrib.auth.models import User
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

    def save(self, *args, **kwargs):
        old_roll_number = None
        if self.pk:
            old_roll_number = (
                Student.objects.filter(pk=self.pk)
                .values_list("roll_number", flat=True)
                .first()
            )

        with transaction.atomic():
            super().save(*args, **kwargs)
            self._sync_user_account(old_roll_number)

    def _sync_user_account(self, old_roll_number):
        if old_roll_number and old_roll_number != self.roll_number:
            old_user = User.objects.filter(username=old_roll_number).first()
            if old_user:
                if old_user.is_staff or old_user.is_superuser:
                    raise RuntimeError(
                        f"Cannot change roll number because {old_roll_number} belongs to a staff account."
                    )
                old_user.username = self.roll_number
                old_user.set_password(self.roll_number)
                old_user.save(update_fields=["username", "password"])
                return

        user = User.objects.filter(username=self.roll_number).first()
        if user:
            if user.is_staff or user.is_superuser:
                raise RuntimeError(
                    f"Cannot create a student account because {self.roll_number} belongs to a staff account."
                )
            user.set_password(self.roll_number)
            user.save(update_fields=["password"])
            return

        User.objects.create_user(username=self.roll_number, password=self.roll_number)

    def delete(self, *args, **kwargs):
        user = User.objects.filter(username=self.roll_number).first()
        with transaction.atomic():
            result = super().delete(*args, **kwargs)
            if user and not user.is_staff and not user.is_superuser:
                user.delete()
        return result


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
