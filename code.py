# Student Record and Academic Management System - Unit 3
# Modular Programming and Persistent Data Management
# Name: Chetan Gadikar | PRN: 2126UDSM1060 | Department: AI & DS

import json
from pathlib import Path

DATA_FILE = Path("students.json")

def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")

def read_number(prompt, minimum=0, maximum=100):
    while True:
        try:
            value = float(input(prompt))
            if minimum <= value <= maximum:
                return value
            print(f"Enter a value from {minimum} to {maximum}.")
        except ValueError:
            print("Please enter a valid number.")

def calculate_average(marks):
    return sum(marks) / len(marks) if marks else 0.0

def calculate_grade(average):
    # Sample grade bands; replace with the official course policy if supplied.
    if average >= 90:
        return "A"
    if average >= 75:
        return "B"
    if average >= 60:
        return "C"
    if average >= 40:
        return "D"
    return "F"

def load_data():
    if not DATA_FILE.exists():
        return {}
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict):
            raise ValueError("The data file must contain a JSON object.")
        return data
    except (json.JSONDecodeError, OSError, ValueError) as error:
        print(f"Could not load saved records: {error}")
        return {}

def save_data(students):
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)
        print("Records saved successfully.")
    except OSError as error:
        print(f"Could not save records: {error}")

def add_student(students):
    print("\n--- Add Student ---")
    roll = read_non_empty("Roll number: ")
    if roll in students:
        print("A record with this roll number already exists.")
        return
    name = read_non_empty("Student name: ")
    department = read_non_empty("Department: ").upper()
    semester = read_non_empty("Semester: ")
    count = int(read_number("Number of subjects: ", 1, 20))
    subjects, marks = [], []
    for index in range(count):
        subject = read_non_empty(f"Subject {index + 1}: ")
        mark = read_number(f"Marks in {subject} (0-100): ")
        subjects.append(subject)
        marks.append(mark)
    attendance = read_number("Attendance percentage (0-100): ")
    students[roll] = {
        "roll": roll, "name": name, "department": department,
        "semester": semester, "subjects": subjects, "marks": marks,
        "attendance": attendance
    }
    save_data(students)
    print("Student record added.")

def display_student(student):
    average = calculate_average(student.get("marks", []))
    print("-" * 48)
    print("Roll number :", student["roll"])
    print("Name        :", student["name"])
    print("Department  :", student["department"])
    print("Semester    :", student["semester"])
    print("Subjects    :", ", ".join(student["subjects"]))
    print("Marks       :", ", ".join(f"{m:g}" for m in student["marks"]))
    print("Attendance  :", f"{student['attendance']:.2f}%")
    print("Average     :", f"{average:.2f}")
    print("Grade       :", calculate_grade(average))

def search_student(students):
    roll = read_non_empty("Enter roll number: ")
    student = students.get(roll)
    if student is None:
        print("Student record not found.")
    else:
        display_student(student)

def update_student(students):
    roll = read_non_empty("Enter roll number to update: ")
    student = students.get(roll)
    if student is None:
        print("Student record not found.")
        return
    print("Press Enter to keep the existing value.")
    for field in ("name", "department", "semester"):
        value = input(f"{field.title()} [{student[field]}]: ").strip()
        if value:
            student[field] = value.upper() if field == "department" else value
    attendance = input(f"Attendance [{student['attendance']}]: ").strip()
    if attendance:
        try:
            number = float(attendance)
            if 0 <= number <= 100:
                student["attendance"] = number
            else:
                print("Attendance must be between 0 and 100; old value kept.")
        except ValueError:
            print("Invalid attendance; old value kept.")
    save_data(students)
    print("Record updated.")

def delete_student(students):
    roll = read_non_empty("Enter roll number to delete: ")
    if roll not in students:
        print("Student record not found.")
        return
    confirm = input(f"Delete {students[roll]['name']}? (yes/no): ").strip().lower()
    if confirm == "yes":
        del students[roll]
        save_data(students)
        print("Record deleted.")
    else:
        print("Delete cancelled.")

def calculate_all_averages(students):
    if not students:
        print("No student records available.")
        return
    for student in students.values():
        average = calculate_average(student["marks"])
        print(f"{student['roll']} - {student['name']}: "
              f"{average:.2f} ({calculate_grade(average)})")

def generate_report(students):
    if not students:
        print("No student records available.")
        return
    print(f"Total students: {len(students)}")
    calculate_all_averages(students)
    scored = [s for s in students.values() if s["marks"]]
    if scored:
        best = max(scored, key=lambda s: calculate_average(s["marks"]))
        print(f"Highest scorer: {best['name']} ({best['roll']})")
        print(f"Average: {calculate_average(best['marks']):.2f}")
    counts = {}
    for student in students.values():
        dept = student["department"]
        counts[dept] = counts.get(dept, 0) + 1
    print("Department-wise count:")
    for department, total in sorted(counts.items()):
        print(f"{department}: {total}")

def display_all(students):
    if not students:
        print("No student records available.")
        return
    for student in students.values():
        display_student(student)

def menu():
    students = load_data()
    while True:
        print("\n===== STUDENT RECORD SYSTEM - UNIT 3 =====")
        print("1. Add student")
        print("2. Search student")
        print("3. Update student")
        print("4. Delete student")
        print("5. Display all records")
        print("6. Calculate averages and grades")
        print("7. Generate report")
        print("8. Save records")
        print("0. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            search_student(students)
        elif choice == "3":
            update_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            display_all(students)
        elif choice == "6":
            calculate_all_averages(students)
        elif choice == "7":
            generate_report(students)
        elif choice == "8":
            save_data(students)
        elif choice == "0":
            save_data(students)
            print("Thank you. Program ended.")
            break
        else:
            print("Invalid choice. Select 0 to 8.")

if __name__ == "__main__":
    menu()
