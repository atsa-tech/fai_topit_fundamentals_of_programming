score = int(input("Результат (0-100): "))
work_type = input("Тип работы (exam/project/practice): ")
absences = int(input("Пропуски (0-5): "))

def rate(result, type, misses):
    if result < 0 or result > 100:
        return "Ошибка: результат должен быть от 0 до 100"
    elif misses < 0 or misses > 5:
        return "Ошибка: пропусков должно быть от 0 до 5"

    if result >= 90:
        level = 3
    elif result >= 75:
        level = 2
    elif result >= 60:
        level = 1
    else:
        level = 0

    if misses > 3 and level > 0:
        level = level - 1

    levels = ["недостаточный", "удовлетворительный", "хороший", "отличный"]

    match type:
        case "exam":
            work = "экзаменационная работа"
        case "project":
            work = "проектная работа"
        case "practice":
            work = "практическая работа"
        case _:
            work = "неизвестный тип работы"

    return work + ": " + levels[level]


print(rate(score, work_type, absences))
print()

tests = [
    (0, "exam", 0, "экзаменационная работа: недостаточный"),
    (59, "project", 0, "проектная работа: недостаточный"),
    (60, "practice", 0, "практическая работа: удовлетворительный"),
    (60, "practice", 4, "практическая работа: недостаточный"),
    (74, "exam", 3, "экзаменационная работа: удовлетворительный"),
    (75, "project", 1, "проектная работа: хороший"),
    (89, "practice", 4, "практическая работа: удовлетворительный"),
    (90, "exam", 5, "экзаменационная работа: хороший"),
    (100, "exam", 0, "экзаменационная работа: отличный"),
    (50, "quiz", 4, "неизвестный тип работы: недостаточный"),
    (101, "exam", 0, "Ошибка: результат должен быть от 0 до 100"),
    (80, "exam", 6, "Ошибка: пропусков должно быть от 0 до 5"),
]

for test in tests:
    answer = rate(test[0], test[1], test[2])
    if answer == test[3]:
        print(test[0], test[1], test[2], "->", answer)
    else:
        print(test[0], test[1], test[2], "->", answer, "- ошибка, ожидалось:", test[3])
    assert answer == test[3]
