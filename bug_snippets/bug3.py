#!/usr/bin/python3
def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num

    average = total / len(numbers)
    return average


def analyze_scores(student_scores):
    report = {}
    for student, scores in student_scores.items():
        avg = calculate_average(scores)
        report[student] = round(avg, 2)
    return report


data = {
    "Ali": [85, 90, 78],
    "Aysel": [],
    "Murad": [92, 88, 95]
}

print(analyze_scores(data))
