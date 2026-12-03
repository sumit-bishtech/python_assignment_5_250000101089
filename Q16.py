# Assignment 5 - Question 16

with open("mode_demo.txt", "w", encoding="utf-8") as file:
    file.write("This is write mode.\n")
with open("mode_demo.txt", "a", encoding="utf-8") as file:
    file.write("This is append mode.\n")
with open("mode_demo.txt", "r", encoding="utf-8") as file:
    print(file.read())
