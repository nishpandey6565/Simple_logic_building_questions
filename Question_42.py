# Write a Python program to:
# 1. Create a dictionary containing student names and their marks.
# 2. Accept a student name from the user.
# 3. Display the marks of that student.
# 4. If the student doesn't exist, display "Student not found".

students = {
    "Amit": 85,
    "Priya": 92,
    "Rahul": 78,
    "Sneha": 88,
    "Neha": 95
}

student_name=input("Enter student name:")

if student_name in students:
    print(f"Marks of {student_name}:{students[student_name]}")
else:
    print(f"Student not found")