# Assignment 5 - Question 32

filename = input("Enter filename: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()
    print("Uppercase:", sum(1 for ch in text if ch.isupper()))
    print("Lowercase:", sum(1 for ch in text if ch.islower()))
except FileNotFoundError:
    print("File not found.")
