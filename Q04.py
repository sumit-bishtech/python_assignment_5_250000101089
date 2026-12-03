# Assignment 5 - Question 04

filename = input("Enter filename: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        line = file.readline()
        while line:
            print(line, end="")
            line = file.readline()
except FileNotFoundError:
    print("File not found.")
