import json
def load_data():
    try:
        with open("students.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return [
            {"name": "Anu", "marks": [80, 87, 98]},
            {"name": "Ann", "marks": [85, 86, 97]},
            {"name": "Meera", "marks": [92, 89, 95]}
        ]

def save_data(student_list):
    with open("students.json", "w") as file:
        json.dump(student_list, file, indent=4)
def view_students(student_list):
    if not student_list:
        print("\nNo student data available.")
        return

    print("\nDisplaying student data")
    print("-----------------------")

    highest_average = 0
    topper_name = ""

    for student in student_list:
        total_marks = 0

        for mark in student["marks"]:
            total_marks = total_marks + mark

        average_marks = round(total_marks / len(student["marks"]), 2)

        if average_marks > highest_average:
            highest_average = average_marks
            topper_name = student["name"]

        print("Name:", student["name"])
        print("Marks:", student["marks"])
        print("Total marks:", total_marks)
        print("Average:", average_marks)
        print()

    print("-----------------------------")
    print("Topper:", topper_name)
    print("Highest Average:", highest_average)
    print("-----------------------------")


def search_student(student_list):
    search_name = input("Enter the student name to search: ")
    found = False

    for student in student_list:
        if student["name"].lower() == search_name.lower():
            found = True
            print("\nStudent found")
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            break

    if not found:
        print("Student not found.")


def update_marks(student_list):
    update_name = input("Enter the student name to update marks: ")
    found = False

    for student in student_list:
        if student["name"].lower() == update_name.lower():
            found = True
            print("\nCurrent details")
            print("Name:", student["name"])
            print("Marks:", student["marks"])

            try:
                m1 = int(input("Enter mark 1: "))
                m2 = int(input("Enter mark 2: "))
                m3 = int(input("Enter mark 3: "))
            except ValueError:
                print("Please enter only numbers for marks.")
                return

            new_marks = [m1, m2, m3]
            student["marks"] = new_marks
            save_data(student_list)

            print("\nUpdated details")
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            break

    if not found:
        print("Student not found.")


def delete_student(student_list):
    delete_name = input("Enter the student name to delete: ")
    found = False

    for student in student_list:
        if student["name"].lower() == delete_name.lower():
            found = True
            print("\nDeleting student")
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            student_list.remove(student)
            save_data(student_list)
            print("Student deleted successfully.")
            break

    if not found:
        print("Student not found.")


def add_student(student_list):
    add_name = input("Enter the student name to add: ")
    found = False

    for student in student_list:
        if student["name"].lower() == add_name.lower():
            found = True
            break

    if found:
        print("Student already exists.")
    else:
        try:
            m1 = int(input("Enter mark 1: "))
            m2 = int(input("Enter mark 2: "))
            m3 = int(input("Enter mark 3: "))
        except ValueError:
            print("Please enter only numbers for marks.")
            return

        new_student = {
            "name": add_name,
            "marks": [m1, m2, m3]
        }

        student_list.append(new_student)
        save_data(student_list)
        print("Student added successfully.")

