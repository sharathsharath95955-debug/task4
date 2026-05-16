import csv

students = []

with open("students.csv", mode="r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        students.append(row)

student_name = input("Enter student name to mark present: ")

found = False

for student in students:

    if student["Name"].lower() == student_name.lower():

        student["Attendance"] = "Present"

        found = True

        print(student["Name"], "marked as Present")

if not found:
    print("Student not found!")

with open("students.csv", mode="w", newline="") as file:

    fieldnames = ["Name", "Attendance"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    writer.writerows(students)

print("\nAttendance updated successfully!")