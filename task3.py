n = int(input("Скільки користувачів потрібно ввести? "))

users = []
i = 0
while i < n:
    name = input("Введіть ім'я: ")
    age = int(input("Введіть вік: "))
    users.append([name, age])
    i += 1

min_age = int(input("Введіть вік, старше якого потрібно знайти користувачів: "))

older = []
for user in users:
    if user[1] > min_age:
        older.append(user[0])

print("Користувачі старші за", min_age, ":", older)