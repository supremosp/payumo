student_name_skgp = input("Enter student name: ")

grade1_skgp = float(input("Enter grade for Subject 1: "))
grade2_skgp = float(input("Enter grade for Subject 2: "))
grade3_skgp = float(input("Enter grade for Subject 3: "))

average_grade_skgp = (grade1_skgp + grade2_skgp + grade3_skgp) / 3

if average_grade_skgp >= 90:
    remark_skgp = "Excellent"
elif average_grade_skgp >= 85:
    remark_skgp = "Very Good"
elif average_grade_skgp >= 80:
    remark_skgp = "Good"
elif average_grade_skgp >= 75:
    remark_skgp = "Fair"
else:
    remark_skgp = "Failed"

print("\n----- STUDENT GRADE ANALYZER -----")
print("Student Name:", student_name_skgp)
print("Average Grade:", round(average_grade_skgp, 2))
print("Remark:", remark_skgp)
