import json
from llm import get_course_recommendation

# Load course catalog
with open("course_catalog.json", "r") as file:
    course_catalog = json.load(file)

# Load student profiles
with open("student_profiles.json", "r") as file:
    students = json.load(file)

print("=" * 60)
print(" AI Course Recommendation Agent")
print("=" * 60)

# Generate recommendations for each student
for student in students:
    print(f"\nStudent: {student['name']}")
    print(f"Goal: {student['goal']}")
    print("-" * 60)

    recommendation = get_course_recommendation(student, course_catalog)

    print(recommendation)
    print("=" * 60)