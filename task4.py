students = [["Олена", 85], ["Іван", 92], ["Марія", 78], ["Сергій", 88],
            ["Анастасія", 95], ["Дмитро", 80], ["Тетяна", 90]]

sorted_students = sorted(students, key=lambda student: student[1], reverse=True)

print("Студенти, відсортовані за оцінками у порядку спадання:")

for student in sorted_students:
    print(student[0], "-", student[1])