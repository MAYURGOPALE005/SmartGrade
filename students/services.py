from decimal import Decimal

def calculate_result(marks):
    total_obtained = sum((m.marks_obtained for m in marks), Decimal("0"))
    total_maximum = sum((Decimal(m.subject.maximum_marks) for m in marks), Decimal("0"))
    percentage = (total_obtained / total_maximum * 100) if total_maximum else Decimal("0")

    if not marks:
        grade, status = "N/A", "No marks entered"
    elif percentage >= 80:
        grade, status = "A", "Pass"
    elif percentage >= 60:
        grade, status = "B", "Pass"
    elif percentage >= 40:
        grade, status = "C", "Pass"
    else:
        grade, status = "F", "Fail"

    return {
        "total_obtained": total_obtained,
        "total_maximum": total_maximum,
        "percentage": percentage.quantize(Decimal("0.01")),
        "grade": grade,
        "status": status,
    }
