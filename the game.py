import random

# code 1
students = {}

print("Student marking list")
while True:
    name = input("Enter student name (or 'done'): ").strip()
    if name.lower() == 'done':
        break

    #while loop
    while True:
        try:
            score = int(input(f"Enter score for {name} (0-100): "))
            if 0 <= score <= 100:
                students[name] = score
                break
            else:
                print("Invalid score!")
        except ValueError:
            print("Please enter a valid number.")

# Final Report
if students:
    print("\n=== Final Class Report ===")
    
    # Alphabetical Order
    for name in sorted(students):
        print(f"{name}: {students[name]}")

    # Calculations
    avg = sum(students.values()) / len(students)
    top_student = max(students, key=students.get)

    print(f"\nClass Average: {avg:.2f}")
    print(f"Top Student: {top_student} with {students[top_student]}")
else:
    print("No student data entered.")

print("\n" + "="*30 + "\n")

# GUESS MY NUMBER 
print("Binary Search Game")
secret_number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Guess a number between 1 and 100: "))
        attempts += 1
        
        if guess < secret_number:
            print("low try again")
        elif guess > secret_number:
            print("high try again")
        else:
            print(f"Correct! It took you {attempts} attempts.")
            break
    except ValueError:
        print("Invalid input. Please enter a number.")