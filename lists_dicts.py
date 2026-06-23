students = [
    {"name": "Alice", "marks": 85, "subject": "Math"},
    {"name": "Bob", "marks": 72, "subject": "Science"},
    {"name": "Charlie", "marks": 90, "subject": "Math"},
    {"name": "Diana", "marks": 68, "subject": "English"},
]

top_student = max(students, key=lambda s: s["marks"])
print(f"Top student: {top_student['name']} with {top_student['marks']} marks")

math_students = [s["name"] for s in students if s["subject"] == "Math"]
print(f"Math students: {math_students}")

average = sum(s["marks"] for s in students) / len(students)
print(f"Class average: {average:.1f}")
