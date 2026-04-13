# students = {}
# while True:
#     name = input("Enter student name (or 'done'): ")
    
#     if name == "done":
#         break
#     while True:
#         score = int(input("Enter score (0-100): "))
        
#         if 0 <= score <= 100:
#             break
#         else:
#             print("Invalid score!")
#         students[name] = score
#         print("\nClass Report:")

# total = sum(students.values())
# average = total / len(students)

# for name, score in students.items():
#     print(name, ":", score)
# print("Average:", average)

# top_student = max(students, key=students.get)
# print("Top student:", top_student, "-", students[top_student])
# for name in sorted(students):
#     print(name, ":", students[name])

#     import random
# number = random.randint(1, 100)
# while True:
#     guess = int(input("Guess: "))
    
#     if guess < number:
#         print("Too Low")
#     elif guess > number:
#         print("Too High")
#     else:
#         print("Correct!")
#         break
  
students = {}

# Data Entry Loop
while True:
    name = input("\nEnter student name (or 'done'): ").strip()
    if name.lower() == 'done':
        break

    # Score input
    score = -1
    while not (0 <= score <= 100):
        try:
            score = int(input(f"Enter score for {name} (0-100): "))
        except ValueError:
            print("Please enter a valid number.")

    students[name] = score

# Report Section
if students:
    print("\n--- Final Report ---")
    
    # Sort and Print
    for name in sorted(students):
        print(f"{name}: {students[name]}")

    # Calculations
    avg = sum(students.values()) / len(students)
    top = max(students, key=students.get)

    print(f"\nAverage Score: {avg:.2f}")
    print(f"Top Student: {top} ({students[top]})")
    import random

def guess_the_number():
    target = random.randint(1, 100)
    print("\nI'm thinking of a number between 1 and 100!")

    while True:
        guess = int(input("Your guess: "))
        
        if guess < target:
            print("Too Low!")
        elif guess > target:
            print("Too High!")
        else:
            print("Correct! You win.")
            break

