# Simple Student Grade Calculator

def calculate_average(grades):
    """Return the average of a list of grades"""
    return sum(grades) / len(grades)

def assign_grade(average):
    """Return a letter grade based on the average"""
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"

# Example usage
students = {
    "Aravindh": [85, 90, 78],
    "Meena": [95, 92, 88],
    "Ravi": [55, 60, 52],
    "Kiran": [35, 40, 30]
}

for name, grades in students.items():
    avg = calculate_average(grades)
    grade = assign_grade(avg)
    print(f"{name}: Average = {avg:.2f}, Grade = {grade}")
