import json

students = [
    {"name" : "Yogesh", "marks" : 80},
    {"name" : "Rahul", "marks" : 76},
    {"name" : "Aditya", "marks" : 84},
    {"name" : "Rohan", "marks": 68},
    {"name" : "Sahil", "marks" : 69}
]

# 1. Display all outputs

def display_students():
    print("\n--------Student Records-----------\n")
    for student in students:
        print(f'{student["name"]} - {student["marks"]}')


# 2. Find Toppers  (marks > 80)

def find_toppers():

    toppers = list(filter(lambda student: student["marks"] > 80, students))

    print("\n---------Topper Students-----------\n")

    for topper in toppers:
        print(f'{topper["name"]} - {topper["marks"]}')

# 3. Add Grace Marks (+5)

def add_grace_marks():

    updated_students = list(map
        (
        lambda student: {
            "name" : student["name"],
            "marks" : student["marks"] + 5
            }, students
        )
    )

    print("\n----- After Adding Grace Marks -----")

    for student in updated_students:
        print(f'{student["name"]} - {student["marks"]}')

    return updated_students

# 4. Calculate Average

def calculate_average():
    total_marks  = sum(student["marks"] for student in students)
    total_students  = len(students)

    average = total_marks/ total_students

    print(f"\n Average Marks : {average:.2f}")

# 5. Save Result to JSON

def save_result():

    with open("students_record.json", "w") as file:
        json.dump(students, file, indent = 3)

    print("\nData saved successfully in result.json")

while True:
    print("\n===== Student Result Analyzer =====")
    print("1. Display All Students")
    print("2. Find Toppers")
    print("3. Add Grace Marks")
    print("4. Calculate Average")
    print("5. Save Result")
    print("6. Exit")

    choice = input("Enter the choice: ")

    if choice == "1":
        display_students()

    elif choice == "2":
        find_toppers()

    elif choice == "3":
        add_grace_marks()

    elif choice == "4":
        calculate_average()

    elif choice == "5":
        save_result()

    elif choice == "6":
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice")