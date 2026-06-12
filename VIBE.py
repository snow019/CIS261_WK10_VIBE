#Shane Grow
#CIS261
#WK10 VIBE Coding


"""Student Grade Calculator"""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import List


FILE_NAME = "student_grades.txt"


class Student:
    """Represents one student record."""

    def __init__(self, name: str, student_id: str, test1: float, test2: float, test3: float):
        self.name = name.strip().title()
        self.id = student_id.strip()
        self.test1 = test1
        self.test2 = test2
        self.test3 = test3
        self.average = calculate_average([test1, test2, test3])
        self.grade = calculate_grade(self.average)

    def to_line(self) -> str:
        return "|".join([
            self.name,
            self.id,
            f"{self.test1:.2f}",
            f"{self.test2:.2f}",
            f"{self.test3:.2f}",
            f"{self.average:.2f}",
            self.grade,
        ])

    @staticmethod
    def from_line(line: str) -> "Student":
        parts = [part.strip() for part in line.split("|")]
        if len(parts) != 7:
            raise ValueError("Invalid student record format.")

        name, student_id, test1, test2, test3, average, grade = parts
        student = Student(name, student_id, float(test1), float(test2), float(test3))
        student.average = float(average)
        student.grade = grade
        return student


def calculate_average(scores: List[float]) -> float:
    """Return the average of three test scores."""
    return sum(scores) / len(scores)


def calculate_grade(average: float) -> str:
    """Return the letter grade for an average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_students(file_name: str) -> List[Student]:
    """Load student records from a pipe-delimited file."""
    students: List[Student] = []
    file_path = Path(file_name)

    if not file_path.exists():
        print(f"No existing records found. A new file will be created: {file_name}")
        return students

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line_number, raw_line in enumerate(file, start=1):
                line = raw_line.strip()
                if not line:
                    continue
                try:
                    students.append(Student.from_line(line))
                except ValueError as exc:
                    print(f"Skipping invalid record on line {line_number}: {exc}")
    except OSError as exc:
        print(f"Error reading file: {exc}")

    return students


def save_students(students: List[Student], file_name: str) -> None:
    """Save student records to a pipe-delimited file."""
    try:
        with open(file_name, "w", encoding="utf-8") as file:
            for student in students:
                file.write(student.to_line() + "\n")
        print(f"Records saved to {file_name}.")
    except OSError as exc:
        print(f"Error saving file: {exc}")


def read_score(prompt: str) -> float:
    """Prompt for a numeric test score and validate the input."""
    while True:
        try:
            score = float(input(prompt).strip())
            if 0 <= score <= 100:
                return score
            print("Please enter a score between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a numeric score.")


def add_student(students: List[Student]) -> None:
    """Prompt the user for a student record and append it."""
    print("\nAdd a New Student")
    name = input("Enter student name: ").strip()
    if not name:
        print("Student name cannot be blank.")
        return

    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be blank.")
        return

    test1 = read_score("Enter Test 1 score: ")
    test2 = read_score("Enter Test 2 score: ")
    test3 = read_score("Enter Test 3 score: ")

    student = Student(name, student_id, test1, test2, test3)
    students.append(student)
    save_students(students, FILE_NAME)
    print(f"Student added: {student.name} ({student.id})")


def display_students(students: List[Student]) -> None:
    """Display all students in a formatted table."""
    if not students:
        print("No student records to display.")
        return

    print("\nStudent Records")
    print("=" * 110)
    print(f"{'Name':<15} {'ID':<10} {'Test 1':>8} {'Test 2':>8} {'Test 3':>8} {'Average':>9} {'Grade':>6}")
    print("-" * 110)
    for student in students:
        print(
            f"{student.name:<15} {student.id:<10} "
            f"{student.test1:>8.2f} {student.test2:>8.2f} {student.test3:>8.2f} "
            f"{student.average:>9.2f} {student.grade:>6}"
        )
    print("=" * 110)


def display_statistics(students: List[Student]) -> None:
    """Display highest, lowest, and class average scores."""
    if not students:
        print("No student records available for statistics.")
        return

    averages = [student.average for student in students]
    print("\nClass Statistics")
    print("=" * 40)
    print(f"Highest Average: {max(averages):.2f}")
    print(f"Lowest Average:  {min(averages):.2f}")
    print(f"Class Average:   {sum(averages) / len(averages):.2f}")
    print("=" * 40)


def search_student(students: List[Student]) -> None:
    """Search for a student by name (case-insensitive)."""
    search_term = input("Enter student name to search: ").strip().lower()
    if not search_term:
        print("Search term cannot be blank.")
        return

    matches = [student for student in students if search_term in student.name.lower()]
    if not matches:
        print("No student found.")
        return

    print("\nMatching Students")
    for student in matches:
        print(
            f"{student.name} | ID: {student.id} | "
            f"Avg: {student.average:.2f} | Grade: {student.grade}"
        )


def show_menu() -> None:
    """Show the main menu options."""
    print("\nStudent Grade Calculator")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Class Statistics")
    print("5. Save Records")
    print("6. Load Records")
    print("ESC. Exit")


def main() -> None:
    """Run the main program loop."""
    students = load_students(FILE_NAME)
    print("\nLoaded student records from student_grades.txt.")

    while True:
        show_menu()
        choice = input("Choose an option: ").strip().upper()

        if choice in ("ESC", "E"):
            save_students(students, FILE_NAME)
            print("Goodbye!")
            sys.exit(0)

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_statistics(students)
        elif choice == "5":
            save_students(students, FILE_NAME)
        elif choice == "6":
            students = load_students(FILE_NAME)
            print("Records reloaded from file.")
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

