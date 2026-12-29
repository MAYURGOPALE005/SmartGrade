from django.db import migrations
from django.contrib.auth.hashers import make_password


def create_student_accounts(apps, schema_editor):
    Student = apps.get_model("students", "Student")
    User = apps.get_model("auth", "User")

    for student in Student.objects.all().iterator():
        user = User.objects.filter(username=student.roll_number).first()
        if user:
            if user.is_staff or user.is_superuser:
                raise RuntimeError(
                    f"Cannot create student account because {student.roll_number} belongs to a staff account."
                )
            user.password = make_password(student.roll_number)
            user.save(update_fields=["password"])
        else:
            User.objects.create(
                username=student.roll_number,
                password=make_password(student.roll_number),
            )


class Migration(migrations.Migration):
    dependencies = [
        ("auth", "0012_alter_user_first_name_max_length"),
        ("students", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_student_accounts, migrations.RunPython.noop),
    ]
