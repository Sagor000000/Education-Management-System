from typing import Dict, List
from . import storage

FIELDS = ["id", "student_id", "course_id", "enroll_date"]
FILE = "enrollments.csv"

def list_enrollments_for_student(student_id: str) -> List[Dict[str, str]]:
    rows = storage.read_csv(FILE, FIELDS)
    return [r for r in rows if r.get("student_id") == student_id]

def enroll_student(student_id: str, course_id: str, enroll_date: str) -> Dict[str, str]:
    rows = storage.read_csv(FILE, FIELDS)
    for r in rows:
        if r.get("student_id") == student_id and r.get("course_id") == course_id:
            return r
    nid = storage.next_id(rows)
    rec = {"id": str(nid), "student_id": student_id, "course_id": course_id, "enroll_date": enroll_date}
    rows.append(rec)
    storage.write_csv(FILE, FIELDS, rows)
    return rec
