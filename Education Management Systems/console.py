import sys
from api import students, courses, attendance, admissions, library, exams, enrollment, progress

def input_str(prompt: str) -> str:
    return input(prompt).strip()

def input_int(prompt: str) -> int:
    v = input_str(prompt)
    try:
        return int(v)
    except Exception:
        return 0

def student_menu() -> None:
    while True:
        print("1. List Students")
        print("2. Add Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("0. Back")
        c = input_str("Choose: ")
        if c == "1":
            for r in students.list_students():
                print(r)
        elif c == "2":
            name = input_str("Name: ")
            email = input_str("Email: ")
            dept = input_str("Department: ")
            print(students.insert_student(name, email, dept))
        elif c == "3":
            sid = input_str("Student ID: ")
            name = input_str("Name (blank skip): ")
            email = input_str("Email (blank skip): ")
            dept = input_str("Department (blank skip): ")
            print(students.update_student(sid, name or None, email or None, dept or None))
        elif c == "4":
            sid = input_str("Student ID: ")
            print(students.delete_student(sid))
        elif c == "0":
            return

def course_menu() -> None:
    while True:
        print("1. List Courses")
        print("2. Add Course")
        print("3. Update Course")
        print("4. Delete Course")
        print("0. Back")
        c = input_str("Choose: ")
        if c == "1":
            for r in courses.list_courses():
                print(r)
        elif c == "2":
            name = input_str("Name: ")
            credits = input_int("Credits: ")
            print(courses.insert_course(name, credits))
        elif c == "3":
            cid = input_str("Course ID: ")
            name = input_str("Name (blank skip): ")
            cred = input_str("Credits (blank skip): ")
            credits = int(cred) if cred else None
            print(courses.update_course(cid, name or None, credits))
        elif c == "4":
            cid = input_str("Course ID: ")
            print(courses.delete_course(cid))
        elif c == "0":
            return

def attendance_menu() -> None:
    while True:
        print("1. Mark Attendance")
        print("2. Show Student Attendance")
        print("0. Back")
        c = input_str("Choose: ")
        if c == "1":
            sid = input_str("Student ID: ")
            cid = input_str("Course ID: ")
            date = input_str("Date (YYYY-MM-DD): ")
            status = input_str("Status (Present/Absent): ")
            print(attendance.mark_attendance(sid, cid, date, status))
        elif c == "2":
            sid = input_str("Student ID: ")
            for r in attendance.list_attendance_for_student(sid):
                print(r)
        elif c == "0":
            return

def admissions_menu() -> None:
    while True:
        print("1. List Applications")
        print("2. Submit Application")
        print("3. Update Application Status")
        print("4. Delete Application")
        print("0. Back")
        c = input_str("Choose: ")
        if c == "1":
            for r in admissions.list_applications():
                print(r)
        elif c == "2":
            name = input_str("Name: ")
            email = input_str("Email: ")
            print(admissions.submit_application(name, email))
        elif c == "3":
            aid = input_str("Application ID: ")
            status = input_str("Status: ")
            print(admissions.update_application_status(aid, status))
        elif c == "4":
            aid = input_str("Application ID: ")
            print(admissions.delete_application(aid))
        elif c == "0":
            return

def library_menu() -> None:
    while True:
        print("1. List Books")
        print("2. Add Book")
        print("3. Update Book")
        print("4. Delete Book")
        print("5. Borrow Book")
        print("6. Return Book")
        print("0. Back")
        c = input_str("Choose: ")
        if c == "1":
            for r in library.list_books():
                print(r)
        elif c == "2":
            title = input_str("Title: ")
            author = input_str("Author: ")
            count = input_int("Available Count: ")
            print(library.add_book(title, author, count))
        elif c == "3":
            bid = input_str("Book ID: ")
            title = input_str("Title (blank skip): ")
            author = input_str("Author (blank skip): ")
            cnt = input_str("Available Count (blank skip): ")
            count = int(cnt) if cnt else None
            print(library.update_book(bid, title or None, author or None, count))
        elif c == "4":
            bid = input_str("Book ID: ")
            print(library.delete_book(bid))
        elif c == "5":
            sid = input_str("Student ID: ")
            bid = input_str("Book ID: ")
            date = input_str("Borrow Date (YYYY-MM-DD): ")
            print(library.borrow_book(sid, bid, date))
        elif c == "6":
            lid = input_str("Loan ID: ")
            date = input_str("Return Date (YYYY-MM-DD): ")
            print(library.return_book(lid, date))
        elif c == "0":
            return

def exams_menu() -> None:
    while True:
        print("1. List Exams")
        print("2. Create Exam")
        print("3. Submit Exam Result")
        print("4. Show Student Results")
        print("0. Back")
        c = input_str("Choose: ")
        if c == "1":
            for r in exams.list_exams():
                print(r)
        elif c == "2":
            cid = input_str("Course ID: ")
            date = input_str("Date (YYYY-MM-DD): ")
            print(exams.create_exam(cid, date))
        elif c == "3":
            sid = input_str("Student ID: ")
            eid = input_str("Exam ID: ")
            scr = input_str("Score: ")
            try:
                score = float(scr)
            except Exception:
                score = 0.0
            print(exams.submit_exam_result(sid, eid, score))
        elif c == "4":
            sid = input_str("Student ID: ")
            for r in exams.list_exam_results_for_student(sid):
                print(r)
        elif c == "0":
            return

def enrollment_menu() -> None:
    while True:
        print("1. Enroll Student")
        print("2. Show Student Enrollments")
        print("3. Show Student Progress")
        print("0. Back")
        c = input_str("Choose: ")
        if c == "1":
            sid = input_str("Student ID: ")
            cid = input_str("Course ID: ")
            date = input_str("Enroll Date (YYYY-MM-DD): ")
            print(enrollment.enroll_student(sid, cid, date))
        elif c == "2":
            sid = input_str("Student ID: ")
            for r in enrollment.list_enrollments_for_student(sid):
                print(r)
        elif c == "3":
            sid = input_str("Student ID: ")
            print(progress.calculate_progress(sid))
        elif c == "0":
            return

def main_menu() -> None:
    while True:
        print("Education Management Systems")
        print("1. Students")
        print("2. Courses")
        print("3. Attendance")
        print("4. Admissions")
        print("5. Library")
        print("6. Exams")
        print("7. Enrollment & Progress")
        print("0. Exit")
        c = input_str("Choose: ")
        if c == "1":
            student_menu()
        elif c == "2":
            course_menu()
        elif c == "3":
            attendance_menu()
        elif c == "4":
            admissions_menu()
        elif c == "5":
            library_menu()
        elif c == "6":
            exams_menu()
        elif c == "7":
            enrollment_menu()
        elif c == "0":
            print("Goodbye")
            return

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        sys.exit(0)
