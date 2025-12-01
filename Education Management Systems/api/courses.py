from typing import Dict, List
from . import storage

FIELDS = ["id", "name", "credits"]
FILE = "courses.csv"

def list_courses() -> List[Dict[str, str]]:
    return storage.read_csv(FILE, FIELDS)

def insert_course(name: str, credits: int) -> Dict[str, str]:
    rows = list_courses()
    nid = storage.next_id(rows)
    rec = {"id": str(nid), "name": name, "credits": str(credits)}
    rows.append(rec)
    storage.write_csv(FILE, FIELDS, rows)
    return rec

def update_course(course_id: str, name: str = None, credits: int = None) -> Dict[str, str]:
    rows = list_courses()
    updated = None
    for r in rows:
        if r.get("id") == course_id:
            if name is not None:
                r["name"] = name
            if credits is not None:
                r["credits"] = str(credits)
            updated = r
            break
    storage.write_csv(FILE, FIELDS, rows)
    return updated

def delete_course(course_id: str) -> bool:
    rows = list_courses()
    new_rows = [r for r in rows if r.get("id") != course_id]
    storage.write_csv(FILE, FIELDS, new_rows)
    return len(new_rows) != len(rows)
