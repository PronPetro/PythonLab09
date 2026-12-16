items = input("Введіть елементи списку через пробіл: ").split()

count = 0
for item in items:
    if len(item) >= 2:
        count += 1

print("Кількість елементів з двома та більше символами:", count)