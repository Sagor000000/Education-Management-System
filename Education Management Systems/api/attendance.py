from typing import Dict, List
from . import storage

FIELDS = ["id", "student_id", "course_id", "date", "status"]
FILE = "attendance.csv"

def list_attendance_for_student(student_id: str) -> List[Dict[str, str]]:
    rows = storage.read_csv(FILE, FIELDS)
    return [r for r in rows if r.get("student_id") == student_id]

def mark_attendance(student_id: str, course_id: str, date: str, status: str) -> Dict[str, str]:
    rows = storage.read_csv(FILE, FIELDS)
    nid = storage.next_id(rows)
    rec = {"id": str(nid), "student_id": student_id, "course_id": course_id, "date": date, "status": status}
    rows.append(rec)
    storage.write_csv(FILE, FIELDS, rows)
    return rec
