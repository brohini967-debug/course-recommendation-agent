import json

def test_course_catalog():
    with open("course_catalog.json", "r") as file:
        courses = json.load(file)
    assert len(courses) > 0

def test_student_profiles():
    with open("student_profiles.json", "r") as file:
        students = json.load(file)
    assert len(students) >= 3