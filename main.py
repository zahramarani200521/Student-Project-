from student.grades import Avg, max, min
from student.status import check_status

name = input("Enter student name: ")

grades = []

for i in range(3):
    grade = float(input("Enter grade: "))
    grades.append(grade)

print("Student:", name)
print("Avg =", Avg(grades))
print("max =", max(grades))
print("min =", min(grades))
print("status =", check_status(Avg(grades)))