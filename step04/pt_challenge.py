# Program: Student Score Analyzer
# Purpose: Collects student test scores, validates inputs, calculates the class average,
#          counts passing students, and displays a bar chart of passing scores.

PASSING_SCORE = 70

# Input: Get and validate the number of students
num_students = int(input("How many students? (1-30): "))
while num_students < 1 or num_students > 30:
    print("Please enter 1 to 30.")
    num_students = int(input("How many students? (1-30): "))

# Processing: Collect scores, validate each one, track total and passing count
total_score = 0
passed_count = 0

for student in range(1, num_students + 1):
    score = float(input(f"Score for student {student}: "))
    while score < 0 or score > 100:
        print("Scores must be 0 to 100.")
        score = float(input(f"Score for student {student}: "))

    total_score += score
    if score >= PASSING_SCORE:
        passed_count += 1

average_score = total_score / num_students

# Build the chart for passing students
chart = ""
if passed_count == 0:
    chart = "none"
else:
    for i in range(passed_count):
        chart += "#"

# Output: Display the summary and passing chart
print(f"\nStudents: {num_students}")
print(f"Average: {average_score:.1f}")
print(f"Passed: {passed_count}")
print(f"Passing chart: {chart}")