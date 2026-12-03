# Assignment 5 - Question 06

filename = input("Enter filename: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        print("Characters:", len(file.read()))
except FileNotFoundError:
    print("File not found.")
