# Assignment 5 - Question 10

filename = input("Enter filename: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        for line in reversed(file.readlines()):
            print(line, end="")
except FileNotFoundError:
    print("File not found.")
