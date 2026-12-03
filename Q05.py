# Assignment 5 - Question 05

filename = input("Enter filename: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()
    for line in lines:
        print(line, end="")
except FileNotFoundError:
    print("File not found.")
