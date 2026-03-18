from tabulate import tabulate
from .db import grades

def show_student_grades(student_id):
    data = list(grades.find({"student_id": student_id}))

    if not data:
        print("Нет даннх")
        return

    table = []
    for g in data:
        table.append([
            g["course_code"],
            g["grade"],
            g.get("assessment_type", "-")
        ])

    print(tabulate(table, headers=["Курс", "Оценка", "Тип"], tablefmt="grid"))

def add_grade(student_id, course_code, grade, assessment_type):
    grades.insert_one({
        "student_id": student_id,
        "course_code": course_code,
        "grade": grade,
        "assessment_type": assessment_type
    })
    print("оценка добавлена")

def dean_analytics():
    pipeline = [
        {
            "$group": {
                "_id": "$course_code",
                "avg": {"$avg": "$grade"},
                "max": {"$max": "$grade"},
                "min": {"$min": "$grade"}
            }
        }
    ]
    result = list(grades.aggregate(pipeline))

    table = []
    for r in result:
        table.append([r["_id"], r["avg"], r["max"], r["min"]])

    print(tabulate(table, headers=["Курс", "Средний", "Макс", "Мин"], tablefmt="grid"))