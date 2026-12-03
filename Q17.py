# Assignment 5 - Question 17

source = input("Enter source filename: ")
destination = input("Enter destination filename: ")
try:
    with open(source, "r", encoding="utf-8") as src:
        content = src.read()
    with open(destination, "w", encoding="utf-8") as dst:
        dst.write(content)
    print("File copied.")
except FileNotFoundError:
    print("Source file not found.")
