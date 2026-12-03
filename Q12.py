# Assignment 5 - Question 12

names = [input(f"Enter student name {i}: ") for i in range(1, 6)]
with open("students.txt", "w", encoding="utf-8") as file:
    for name in names:
        file.write(name + "\n")
print("Names saved in students.txt")
