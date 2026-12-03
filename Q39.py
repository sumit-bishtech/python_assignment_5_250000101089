# Assignment 5 - Question 39

source = input("Enter source filename: ")
destination = input("Enter destination filename: ")
try:
    with open(source, "r", encoding="utf-8") as file:
        text = file.read()
    with open(destination, "w", encoding="utf-8") as file:
        file.write(text[::-1])
    print("Reversed content saved.")
except FileNotFoundError:
    print("Source file not found.")
