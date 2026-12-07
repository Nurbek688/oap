# Студенттердің үлгерімін есептеу бағдарламасы

# Бағаны тексеру
def get_score():
    while True:
        try:
            score = float(input("Студенттің бағасын енгізіңіз (0-100): "))

            if 0 <= score <= 100:
                return score
            else:
                print("Қате! Баға 0 мен 100 арасында болуы керек.")

        except ValueError:
            print("Қате! Сан енгізіңіз.")


# Студент қосу
def add_student(students):
    name = input("Студенттің атын енгізіңіз: ")

    if name.strip() == "":
        print("Аты бос болмауы керек!")
        return

    score = get_score()

    students.append({
        "name": name,
        "score": score
    })

    print("Студент сәтті қосылды!")


# Студенттің бағасын өзгерту
def edit_score(students):
    if not students:
        print("Студенттер тізімі бос!")
        return

    show_results(students)

    try:
        number = int(input("Студент нөмірін енгізіңіз: "))

        if 1 <= number <= len(students):
            print("Жаңа бағаны енгізіңіз:")
            students[number - 1]["score"] = get_score()
            print("Баға өзгертілді!")
        else:
            print("Мұндай нөмір жоқ.")

    except ValueError:
        print("Қате! Бүтін сан енгізіңіз.")


# Результатты көрсету
def show_results(students):
    if not students:
        print("Студенттер тізімі бос!")
        return

    print("\n--- Студенттер тізімі ---")

    for i, student in enumerate(students, 1):
        print(i, student["name"], "-", student["score"])

    scores = [s["score"] for s in students]

    average = sum(scores) / len(scores)
    best = max(students, key=lambda s: s["score"])
    passed = sum(1 for s in students if s["score"] >= 50)

    print("\n--- Жалпы нәтиже ---")
    print("Орташа балл:", round(average, 2))
    print("Ең жоғары нәтиже:", best["name"], "-", best["score"])
    print("Өткен студенттер саны:", passed)


# Негізгі функция
def main():
    students = []

    while True:
        print("\n===== БАСТЫ МЕНЮ =====")
        print("1. Студент қосу")
        print("2. Бағаны өзгерту")
        print("3. Нәтижені көрсету")
        print("0. Бағдарламадан шығу")

        choice = input("Таңдауыңызды енгізіңіз: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            edit_score(students)

        elif choice == "3":
            show_results(students)

        elif choice == "0":
            print("Бағдарлама аяқталды!")
            break

        else:
            print("Қате таңдау! Қайта енгізіңіз.")


main()
