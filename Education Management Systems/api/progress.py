from typing import Dict
from . import enrollment, exams

def calculate_progress(student_id: str) -> Dict[str, float]:
    enrs = enrollment.list_enrollments_for_student(student_id)
    total = len(enrs)
    results = exams.list_exam_results_for_student(student_id)
    passed = 0
    course_pass = {}
    for r in results:
        try:
            s = float(r.get("score", "0"))
        except ValueError:
            s = 0.0
        if s >= 50.0:
            course_pass[r.get("exam_id", "")] = True
    passed = len(course_pass)
    pct = 0.0
    if total > 0:
        pct = round((passed / total) * 100.0, 2)
    return {"enrolled_courses": float(total), "passed_exams": float(passed), "progress_percent": pct}
