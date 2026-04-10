grades_skgp = []

for i_skgp in range(5):
    grade = float(input(f"Enter grade {i_skgp + 1}: "))
    grades_skgp.append(grade)

average_grade_skgp = sum(grades_skgp) / len(grades_skgp)
highest_grade_skgp = max(grades_skgp)
lowest_grade_skgp = min(grades_skgp)

print("\nAverage Grade:", round(average_grade_skgp, 2))
print("Highest Grade:", highest_grade_skgp)
print("Lowest Grade:", lowest_grade_skgp)
