# Assignment 5 - Question 01

filename = input("Enter existing filename: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found. Create the file first.")
