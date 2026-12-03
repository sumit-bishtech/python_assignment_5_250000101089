# Assignment 5 - Question 21

filename = input("Enter filename: ")
try:
    file = open(filename, "r", encoding="utf-8")
    print(file.read())
    file.close()
except FileNotFoundError:
    print("File not found.")
