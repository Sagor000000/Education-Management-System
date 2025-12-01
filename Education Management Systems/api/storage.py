import os
import csv
from typing import List, Dict, Iterable

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")

def ensure_dir() -> None:
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR, exist_ok=True)

def path(name: str) -> str:
    ensure_dir()
    return os.path.join(DATA_DIR, name)

def read_csv(file_name: str, fieldnames: List[str]) -> List[Dict[str, str]]:
    p = path(file_name)
    if not os.path.exists(p):
        with open(p, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
        return []
    with open(p, "r", newline="") as f:
        r = csv.DictReader(f)
        return [dict(row) for row in r]

def write_csv(file_name: str, fieldnames: List[str], rows: Iterable[Dict[str, str]]) -> None:
    p = path(file_name)
    with open(p, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for row in rows:
            w.writerow(row)

def next_id(rows: Iterable[Dict[str, str]]) -> int:
    m = 0
    for r in rows:
        try:
            v = int(r.get("id", 0))
        except ValueError:
            v = 0
        if v > m:
            m = v
    return m + 1
