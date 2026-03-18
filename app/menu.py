from .cli import show_student_grades, add_grade, dean_analytics

def menu():
    while True:
        print("\n1. Оценки студента")
        print("2. Добавить оценку")
        print("3. Аналитика")
        print("0. Выход")

        choice = input("> ")
        if choice == "1":
            sid = input("ID студента: ")
            show_student_grades(sid)

        elif choice == "2":
            sid = input("ID студента: ")
            course = input("Курс: ")
            grade = int(input("Оценка: "))
            atype = input("Тип: ")
            add_grade(sid, course, grade, atype)
        elif choice == "3":
            dean_analytics()
        elif choice == "0":
            break