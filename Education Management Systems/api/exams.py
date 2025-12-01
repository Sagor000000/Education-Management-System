from typing import Dict, List
from . import storage

EXAM_FIELDS = ["id", "course_id", "date"]
EXAM_FILE = "exams.csv"

RESULT_FIELDS = ["id", "exam_id", "student_id", "score"]
RESULT_FILE = "exam_results.csv"

def list_exams() -> List[Dict[str, str]]:
    return storage.read_csv(EXAM_FILE, EXAM_FIELDS)

def create_exam(course_id: str, date: str) -> Dict[str, str]:
    rows = list_exams()
    nid = storage.next_id(rows)
    rec = {"id": str(nid), "course_id": course_id, "date": date}
    rows.append(rec)
    storage.write_csv(EXAM_FILE, EXAM_FIELDS, rows)
    return rec

def list_exam_results_for_student(student_id: str) -> List[Dict[str, str]]:
    rows = storage.read_csv(RESULT_FILE, RESULT_FIELDS)
    return [r for r in rows if r.get("student_id") == student_id]

def submit_exam_result(student_id: str, exam_id: str, score: float) -> Dict[str, str]:
    rows = storage.read_csv(RESULT_FILE, RESULT_FIELDS)
    nid = storage.next_id(rows)
    rec = {"id": str(nid), "exam_id": exam_id, "student_id": student_id, "score": str(score)}
    rows.append(rec)
    storage.write_csv(RESULT_FILE, RESULT_FIELDS, rows)
    return rec
