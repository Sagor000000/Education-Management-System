from typing import Dict, List
from . import storage

FIELDS = ["id", "name", "email", "department"]
FILE = "students.csv"

def list_students() -> List[Dict[str, str]]:
    return storage.read_csv(FILE, FIELDS)

def insert_student(name: str, email: str, department: str) -> Dict[str, str]:
    rows = list_students()
    nid = storage.next_id(rows)
    rec = {"id": str(nid), "name": name, "email": email, "department": department}
    rows.append(rec)
    storage.write_csv(FILE, FIELDS, rows)
    return rec

def update_student(student_id: str, name: str = None, email: str = None, department: str = None) -> Dict[str, str]:
    rows = list_students()
    updated = None
    for r in rows:
        if r.get("id") == student_id:
            if name is not None:
                r["name"] = name
            if email is not None:
                r["email"] = email
            if department is not None:
                r["department"] = department
            updated = r
            break
    storage.write_csv(FILE, FIELDS, rows)
    return updated

def delete_student(student_id: str) -> bool:
    rows = list_students()
    new_rows = [r for r in rows if r.get("id") != student_id]
    storage.write_csv(FILE, FIELDS, new_rows)
    return len(new_rows) != len(rows)
