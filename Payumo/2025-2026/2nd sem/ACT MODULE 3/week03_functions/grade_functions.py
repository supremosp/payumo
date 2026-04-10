def calculate_average_skgp(grades):
    return sum(grades) / len(grades)


def get_remark_skgp(averagegrade_skgp):
    if averagegrade_skgp >= 90:
        return "Excellent"
    elif averagegrade_skgp >= 85:
        return "Very Good"
    elif averagegrade_skgp >= 80:
        return "Good"
    elif averagegrade_skgp >= 75:
        return "Fair"
    else:
        return "Failed"


grade1_skgp = float(input("Enter grade for Subject 1: "))
grade2_skgp = float(input("Enter grade for Subject 2: "))
grade3_skgp = float(input("Enter grade for Subject 3: "))

average_grade_skgp = calculate_average_skgp([grade1_skgp, grade2_skgp, grade3_skgp])
remark_skgp = get_remark_skgp(average_grade_skgp)

print("\n----- GRADE PROCESSOR -----")
print("Average Grade:", round(average_grade_skgp, 2))
print("Remark:", remark_skgp)
