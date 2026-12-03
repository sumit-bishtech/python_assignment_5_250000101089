# Assignment 5 - Question 03

filename = input("Enter filename: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        print(file.read(10))
except FileNotFoundError:
    print("File not found.")
