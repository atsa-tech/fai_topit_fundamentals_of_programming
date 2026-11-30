measurements = [12, 15, 11, 18, 18, 9, 21, 15, 7, 18]

total = 0
smallest = measurements[0]
biggest = measurements[0]
even_count = 0

for x in measurements:
    total = total + x
    if x < smallest:
        smallest = x
    if x > biggest:
        biggest = x
    if x % 2 == 0:
        even_count = even_count + 1

average = total / len(measurements)

above_average = 0
for x in measurements:
    if x > average:
        above_average = above_average + 1

print("Сумма:", total)
print("Минимум:", smallest)
print("Максимум:", biggest)
print("Четных значений:", even_count)
print("Среднее:", average)
print("Значений больше среднего:", above_average)

def num_find(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1


number = int(input("Какое число искать: "))
print("Индекс первого вхождения:", num_find(measurements, number))


def is_prime(num):
    for i in range (2, int(num**(1/2))+1):
        if num % i == 0:
            return f"Число {num} не простое"
    return f"Число {num} простое"

print (is_prime(int(input("Какое число проверить на простоту: "))))


def selection_sort (arr):
    n = len (arr)
    for i in range (n - 1):
        min_idx = i
        for j in range (i + 1, n):
            if arr[j]<arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def binary_search (arr, ans):
    left, right = 0, len(arr)-1
    while left<=right:
        mid = (left+right) // 2
        if arr[mid] == ans:
            return mid
        elif arr[mid] < ans:
            left = mid + 1
        else:
            right = mid - 1
    return -1

arr = [7, 5, 3, 5, 6, 7, 7, 5, 455, 344, 3, 5, 56 ]
print (binary_search(arr, 344))
print (selection_sort(arr))
