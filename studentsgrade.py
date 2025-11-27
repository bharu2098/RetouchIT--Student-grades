# Function to get student marks
def get_marks():
    print("Enter marks for 5 subjects:")
    marks = []
    for i in range(1, 6):
        mark = float(input(f"Subject {i}: "))
        marks.append(mark)
    return marks

# Function to calculate total
def calculate_total(marks):
    return sum(marks)

# Function to calculate average
def calculate_average(total):
    return total / 5

# Function to determine grade
def determine_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"

# Function to display result
def display_result(total, average, grade):
    print("\n--- Student Result ---")
    print(f"Total Marks : {total}")
    print(f"Average     : {average:.2f}")
    print(f"Grade       : {grade}")

# Main function
def main():
    marks = get_marks()
    total = calculate_total(marks)
    average = calculate_average(total)
    grade = determine_grade(average)
    display_result(total, average, grade)

# Run the program
main()
