students = [
    ("Анна", 21, 4.5),
    ("Петр", 22, 4.2),
    ("Мария", 19, 4.8),
    ("Иван", 20, 3.9),
    ("Ольга", 23, 4.6),
]

print("Студенты старше 20 лет:")
for name, age, gpa in students:
    if age > 20:
        print(f"- {name} ({age}), средний балл: {gpa}")

best = max(students, key=lambda s: s[2])
print(f"\nЛучший студент: {best[0]}, средний балл: {best[2]}")

print("\nОтсортированный список:")
for name, age, gpa in sorted(students, key=lambda s: s[0]):
    print(f"- {name} ({age}), средний балл: {gpa}")
