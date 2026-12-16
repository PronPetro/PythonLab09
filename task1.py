numbers = list(map(int, input("Введіть числа через пробіл: ").split()))

total = 0
for number in numbers:
    total += number

print("Сума елементів списку:", total)