# Assignment 5 - Question 08

filename = input("Enter filename: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        print("Words:", len(file.read().split()))
except FileNotFoundError:
    print("File not found.")
