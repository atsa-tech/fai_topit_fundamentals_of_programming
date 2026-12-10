students = {
    "Анна": [78, 91, 84, 88],
    "Борис": [60, 72, 68],
    "Дарья": [95, 93, 97, 90],
    "Илья": [55, 61],
}

def mean(values):
    if len(values) == 0:
        return None
    total = 0
    for v in values:
        total = total + v
    return total / len(values)

def minimum(values):
    if len(values) == 0:
        return None
    result = values[0]
    for v in values:
        if v < result:
            result = v
    return result

def maximum(values):
    if len(values) == 0:
        return None
    result = values[0]
    for v in values:
        if v > result:
            result = v
    return result

def classify(score):
    if score is None:
        return "нет данных"
    if score >= 90:
        return "отличный"
    if score >= 75:
        return "хороший"
    if score >= 60:
        return "удовлетворительный"
    return "недостаточный"

def student_summary(name, results):
    return {
        "name": name,
        "mean": mean(results),
        "min": minimum(results),
        "max": maximum(results),
        "category": classify(mean(results)),
    }

def find_top_students(students):
    best = None
    for name in students:
        average = mean(students[name])
        if average is not None and (best is None or average > best):
            best = average
    top = []
    for name in students:
        if best is not None and mean(students[name]) == best:
            top.append(name)
    return top

def group_summary(students):
    categories = {
        "отличный": 0,
        "хороший": 0,
        "удовлетворительный": 0,
        "недостаточный": 0,
        "нет данных": 0,
    }
    all_results = []

    for name in students:
        info = student_summary(name, students[name])
        categories[info["category"]] = categories[info["category"]] + 1
        for r in students[name]:
            all_results.append(r)

    return {
        "count": len(students),
        "group_mean": mean(all_results),
        "categories": categories,
        "top": find_top_students(students),
    }

def get_mean(item): # item у нас student_summary
    return item["mean"]

def format_report(student_data, group_data):
    lines = ["Результаты студентов:"]
    with_results = []
    for item in student_data:
        if item["mean"] is None:
            lines.append(item["name"] + ": нет результатов")
        else:
            with_results.append(item)
            lines.append(
                item["name"] + ": среднее " + str(round(item["mean"], 2))
                + ", мин " + str(item["min"])
                + ", макс " + str(item["max"])
                + ", " + item["category"]
            )

    lines.append("")
    lines.append("Рейтинг:")
    ranking = sorted(with_results, key=get_mean, reverse=True)
    place = 1
    for item in ranking:
        lines.append(str(place) + ". " + item["name"] + " - " + str(round(item["mean"], 2)))
        place = place + 1

    lines.append("")
    lines.append("Категории:")
    for category in group_data["categories"]:
        lines.append(category + ": " + str(group_data["categories"][category]))

    lines.append("")
    if group_data["group_mean"] is None:
        lines.append("Средний результат группы: нет данных")
    else:
        lines.append("Средний результат группы: " + str(round(group_data["group_mean"], 2)))

    if len(group_data["top"]) == 0:
        lines.append("Лидеры: нет")
    else:
        lines.append("Лидеры: " + ", ".join(group_data["top"]))

    return "\n".join(lines)

def make_report(group):
    student_data = []
    for name in group:
        student_data.append(student_summary(name, group[name]))
    return format_report(student_data, group_summary(group))

print(make_report(students))
print()

normal = {"Анна": [78, 91, 84, 88], "Борис": [60, 72, 68]}
assert find_top_students(normal) == ["Анна"]
assert group_summary(normal)["count"] == 2

single = {"Анна": [80]}
assert find_top_students(single) == ["Анна"]
assert group_summary(single)["group_mean"] == 80

tie = {"Анна": [90, 80], "Борис": [85], "Илья": [50]}
assert find_top_students(tie) == ["Анна", "Борис"]
assert group_summary({})["group_mean"] is None
assert find_top_students({}) == []
assert make_report({}).endswith("Лидеры: нет")

empty = {"Анна": [], "Борис": [70]}
assert student_summary("Анна", [])["category"] == "нет данных"
assert find_top_students(empty) == ["Борис"]
assert group_summary(empty)["categories"]["нет данных"] == 1
assert classify(59) == "недостаточный"
assert classify(60) == "удовлетворительный"
assert classify(74) == "удовлетворительный"
assert classify(75) == "хороший"
assert classify(89) == "хороший"
assert classify(90) == "отличный"

copy = {}
for name in students:
    copy[name] = list(students[name])
make_report(students)
assert students == copy
