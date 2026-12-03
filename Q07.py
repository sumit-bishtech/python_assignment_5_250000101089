# Assignment 5 - Question 07

filename = input("Enter filename: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        print("Lines:", len(file.readlines()))
except FileNotFoundError:
    print("File not found.")
