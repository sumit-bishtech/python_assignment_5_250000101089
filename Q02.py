# Assignment 5 - Question 02

filename = input("Enter filename: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()
    print(content)
except FileNotFoundError:
    print("File not found.")
