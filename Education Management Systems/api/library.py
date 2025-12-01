from typing import Dict, List
from . import storage

BOOK_FIELDS = ["id", "title", "author", "available_count"]
BOOK_FILE = "library_books.csv"

LOAN_FIELDS = ["id", "student_id", "book_id", "borrow_date", "return_date"]
LOAN_FILE = "library_loans.csv"

def list_books() -> List[Dict[str, str]]:
    return storage.read_csv(BOOK_FILE, BOOK_FIELDS)

def add_book(title: str, author: str, available_count: int) -> Dict[str, str]:
    rows = list_books()
    nid = storage.next_id(rows)
    rec = {"id": str(nid), "title": title, "author": author, "available_count": str(available_count)}
    rows.append(rec)
    storage.write_csv(BOOK_FILE, BOOK_FIELDS, rows)
    return rec

def update_book(book_id: str, title: str = None, author: str = None, available_count: int = None) -> Dict[str, str]:
    rows = list_books()
    updated = None
    for r in rows:
        if r.get("id") == book_id:
            if title is not None:
                r["title"] = title
            if author is not None:
                r["author"] = author
            if available_count is not None:
                r["available_count"] = str(available_count)
            updated = r
            break
    storage.write_csv(BOOK_FILE, BOOK_FIELDS, rows)
    return updated

def delete_book(book_id: str) -> bool:
    rows = list_books()
    new_rows = [r for r in rows if r.get("id") != book_id]
    storage.write_csv(BOOK_FILE, BOOK_FIELDS, new_rows)
    return len(new_rows) != len(rows)

def borrow_book(student_id: str, book_id: str, borrow_date: str) -> Dict[str, str]:
    books = list_books()
    target = None
    for b in books:
        if b.get("id") == book_id:
            target = b
            break
    if target is None:
        return None
    count = int(target.get("available_count", "0"))
    if count <= 0:
        return None
    target["available_count"] = str(count - 1)
    storage.write_csv(BOOK_FILE, BOOK_FIELDS, books)
    loans = storage.read_csv(LOAN_FILE, LOAN_FIELDS)
    nid = storage.next_id(loans)
    rec = {"id": str(nid), "student_id": student_id, "book_id": book_id, "borrow_date": borrow_date, "return_date": ""}
    loans.append(rec)
    storage.write_csv(LOAN_FILE, LOAN_FIELDS, loans)
    return rec

def return_book(loan_id: str, return_date: str) -> Dict[str, str]:
    loans = storage.read_csv(LOAN_FILE, LOAN_FIELDS)
    updated = None
    for l in loans:
        if l.get("id") == loan_id:
            if not l.get("return_date"):
                l["return_date"] = return_date
                updated = l
            break
    storage.write_csv(LOAN_FILE, LOAN_FIELDS, loans)
    if updated is None:
        return None
    books = list_books()
    for b in books:
        if b.get("id") == updated.get("book_id"):
            count = int(b.get("available_count", "0"))
            b["available_count"] = str(count + 1)
            break
    storage.write_csv(BOOK_FILE, BOOK_FIELDS, books)
    return updated
