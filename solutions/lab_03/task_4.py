def arithmetic_mean(values: list[float]) -> float:
    if len(values) == 0:
        return 0.0
    total = 0
    for v in values:
        total = total + v
    return total / len(values)


def normalize_name(name: str) -> str:
    parts = name.split()
    if len(parts) == 0:
        return ""
    result = []
    for p in parts:
        result.append(p.capitalize())
    return " ".join(result)


def build_report(
    student: str,
    results: list[int],
    *,
    precision: int = 2,
    prefix: str = "Результат",
) -> str:
    if len(results) == 0:
        return prefix + ": " + student + " - нет результатов"
    mean = arithmetic_mean(results)
    return prefix + ": " + student + " - среднее " + str(round(mean, precision))


def collect_tags(*tags: str, lowercase: bool = True) -> tuple[str, ...]:
    result = []
    for tag in tags:
        tag = tag.strip()
        if lowercase:
            tag = tag.lower()
        if tag != "" and tag not in result:
            result.append(tag)
    return tuple(result)


assert arithmetic_mean([1, 2, 3]) == 2
assert arithmetic_mean([5]) == 5
assert arithmetic_mean([]) == 0.0

assert normalize_name("  иван   ПЕТРОВ ") == "Иван Петров"
assert normalize_name("анна") == "Анна"
assert normalize_name("   ") == ""

assert build_report("Анна", [5, 4]) == "Результат: Анна - среднее 4.5"
assert build_report("Анна", [5, 4], precision=0) == "Результат: Анна - среднее 4.0"
assert build_report("Анна", []) == "Результат: Анна - нет результатов"

assert collect_tags(" A ", "a", "", "b") == ("a", "b")
assert collect_tags("A", "a", lowercase=False) == ("A", "a")
assert collect_tags() == ()

print(arithmetic_mean([4, 5, 3]))
print(normalize_name("  мария   иванова "))
print(build_report("Анна", [5, 4, 5], precision=1, prefix="Итог"))
print(collect_tags("Python", " python ", "", "Algo"))

args = ["Борис", [3, 4, 5]]
kwargs = {"precision": 1, "prefix": "Итог"}
print(build_report(*args, **kwargs))

tags = ["a", "B", "b"]
print(collect_tags(*tags))

course = "Алгоритмы"


def outer():
    counter = 0

    def inner():
        nonlocal counter
        counter = counter + 1
        print(course, "- вызов", counter)

    inner()
    inner()
    return counter


print("counter после вызовов:", outer())
print("course не изменился:", course)


def add_result_bad(value, results=[]):
    results.append(value)
    return results


def add_result(value, results=None):
    if results is None:
        results = []
    results.append(value)
    return results


print(add_result_bad(1))
print(add_result_bad(2))
print(add_result(1))
print(add_result(2))

assert add_result(1) == [1]
assert add_result(2) == [2]

def apply_to_results(operation, values):
    result = []
    for v in values:
        result.append(operation(v))
    return result


def check(x):
    return x + 5


def make_threshold_checker(threshold):
    def check(result):
        return result >= threshold
    return check

results = [45, 60, 72, 88, 95]

print(apply_to_results(check, results))
print(apply_to_results(lambda x: x * 2, results))

check_60 = make_threshold_checker(60)
check_85 = make_threshold_checker(85)

print(apply_to_results(check_60, results))
print(apply_to_results(check_85, results))
print(check_60(60), check_85(60))
