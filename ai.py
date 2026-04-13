
students = {}

while True:
    name = input("Enter student name (or 'done'): ")
    if name.lower() == 'done':
        break
    score = -1
    while not (0 <= score <= 100):
        try:
            score = int(input(f"Enter {name}'s score (0-100): "))
        except ValueError:
            print("Please enter a valid number.")

    students[name] = score

print("\n=== Final Class Report ===")

if students:

    print("\nStudents (Alphabetical):")
    for name in sorted(students):
        print(f"{name}: {students[name]}")

    avg = sum(students.values()) / len(students)
    top_name = max(students, key=students.get)

    print(f"\nClass Average: {avg:.2f}")
    print(f"Top Student: {top_name} ({students[top_name]})")
else:
    print("No data recorded.")
