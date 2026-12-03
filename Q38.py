# Assignment 5 - Question 38

source = input("Enter source filename: ")
destination = input("Enter destination filename: ")
try:
    with open(source, "r", encoding="utf-8") as file:
        text = file.read()
    with open(destination, "w", encoding="utf-8") as file:
        file.write(text.upper())
    print("Uppercase content saved.")
except FileNotFoundError:
    print("Source file not found.")
