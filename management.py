# PROJECT

# STUDENT RECORD MANAGEMENT SYSTEM
# A PROGRAM WHICH STORES,UPDATES,SEARCHES AND DELETE STUDENT RECORDS USING LISTS,DICTIONARIES
#TUPLES AND SETS


# DATA STRUCTURE TO USE::
# DICTIONARY
#LIST
#TUPLE
#SET
#FILE HANDLING



# Simple Student Record Management System
# Uses: List, Dictionary, Tuple, Set


SUBJECTS = ("Math", "Physics", "Chemistry")


students = []


def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")

    marks = {}
    for subj in SUBJECTS:
        m = int(input(f"Enter marks for {subj}: "))
        marks[subj] = m

    student = {
        "roll": roll,
        "name": name,
        "marks": marks
    }

    students.append(student)
    print("Student Added Successfully!\n")


def search_student():
    roll = input("Enter Roll Number to Search: ")

    for s in students:
        if s["roll"] == roll:
            print("Record Found:")
            print(s)
            return
    print("Student Not Found.\n")


def update_marks():
    roll = input("Enter Roll Number to Update: ")

    for s in students:
        if s["roll"] == roll:
            print("Enter new marks:")
            for subj in SUBJECTS:
                new_marks = int(input(f"{subj}: "))
                s["marks"][subj] = new_marks
            print("Marks Updated!\n")
            return
    print("Student Not Found.\n")


def delete_student():
    roll = input("Enter Roll Number to Delete: ")

    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Record Deleted!\n")
            return
    print("Student Not Found.\n")


def display_all():
    print("\n--- All Student Records ---")
    for s in students:
        print(s)
    print()


def remove_duplicates():
    unique_rolls = set()
    unique_students = []

    for s in students:
        if s["roll"] not in unique_rolls:
            unique_students.append(s)
            unique_rolls.add(s["roll"])

    print(f"Removed {len(students) - len(unique_students)} duplicate entries.\n")
    return unique_students



while True:
    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Marks")
    print("4. Delete Student")
    print("5. Display All Students")
    print("6. Remove Duplicate Records")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        search_student()
    elif choice == "3":
        update_marks()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        display_all()
    elif choice == "6":
        students = remove_duplicates()
    elif choice == "7":
        print("Exiting...")
        break
    else:
        print("Invalid choice.\n")