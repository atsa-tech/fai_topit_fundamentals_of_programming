submissions = [
    ("anna", "lab_01", 5),
    ("boris", "lab_01", 4),
    ("anna", "lab_02", 5),
    ("daria", "lab_01", 3),
    ("boris", "lab_02", 5),
    ("anna", "lab_01", 4),
]

students = set()
labs = set()
attempts = {}
best_beta = {}
best =  {}
count = {}

# top_result = 0
#
# for i in submissions:
#     if i[2] > top_result:
#         top_result = i[2]     Если нужно посчитать только лучшие работы на максимальный балл

def add_submission(student, lab, result):
    students.add(student)
    labs.add(lab)
    if student not in attempts:
        attempts[student] = []
    attempts[student].append({lab: result})
    key = (student, lab)
    if key not in best or result > best[key]:
        best[key] = result
    if key not in count:
        count[key] = 0
    count[key] = count[key] + 1

def both_labs():
    lab1 = set()
    lab2 = set()
    for key in count:
        if key[1] == "lab_01":
            lab1.add(key[0])
        if key[1] == "lab_02":
            lab2.add(key[0])
    return lab1 & lab2


for s in submissions:
    add_submission(s[0], s[1], s[2])

print("Студенты:", students)
print("Работы:", labs)
print("Попытки студентов:", attempts)
print("Лучшие результаты:", best)
print("Количество попыток:", count)
print("Сдавали обе работы:", both_labs())

add_submission("daria", "lab_03", 4)
add_submission("anna", "lab_02", 3)

# print (labs, attempts) Быстро проверил, что база обновилась
# print("Сдавали обе работы:", both_labs())
# print("Попытки daria:", attempts["daria"])
# print("Лучший результат anna lab_02:", best[("anna", "lab_02")])
# print("Попыток anna lab_02:", count[("anna", "lab_02")])

print()
new_patch = ['student anna',
'best anna lab_01',
'attempts boris lab_02',
'completed lab_01']

def run_query(line):
    parts = line.split()
    if len(parts) == 0:
        return "Пустая команда"

    if parts[0] == "student" and len(parts) == 2:
        if parts[1] in attempts:
            return attempts[parts[1]]
        return "Студент не найден"

    elif parts[0] == "best" and len(parts) == 3:
        key = (parts[1], parts[2])
        if key in best:
            return best[key]
        return "Нет такой записи"

    elif parts[0] == "attempts" and len(parts) == 3:
        key = (parts[1], parts[2])
        if key in count:
            return count[key]
        return "Нет такой записи"

    elif parts[0] == "completed" and len(parts) == 2:
        names = []
        for key in count:
            if key[1] == parts[1]:
                names.append(key[0])
        if len(names) == 0:
            return "Работа не найдена"
        return names

    else:
        return "Неизвестная команда"

for line in new_patch:
    print (line+':', run_query(line))