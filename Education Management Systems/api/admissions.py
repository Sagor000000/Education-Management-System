from typing import Dict, List
from . import storage

FIELDS = ["id", "name", "email", "status"]
FILE = "admissions.csv"

def list_applications() -> List[Dict[str, str]]:
    return storage.read_csv(FILE, FIELDS)

def submit_application(name: str, email: str) -> Dict[str, str]:
    rows = list_applications()
    nid = storage.next_id(rows)
    rec = {"id": str(nid), "name": name, "email": email, "status": "submitted"}
    rows.append(rec)
    storage.write_csv(FILE, FIELDS, rows)
    return rec

def update_application_status(app_id: str, status: str) -> Dict[str, str]:
    rows = list_applications()
    updated = None
    for r in rows:
        if r.get("id") == app_id:
            r["status"] = status
            updated = r
            break
    storage.write_csv(FILE, FIELDS, rows)
    return updated

def delete_application(app_id: str) -> bool:
    rows = list_applications()
    new_rows = [r for r in rows if r.get("id") != app_id]
    storage.write_csv(FILE, FIELDS, new_rows)
    return len(new_rows) != len(rows)
