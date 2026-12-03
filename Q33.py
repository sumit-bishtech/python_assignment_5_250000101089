# Assignment 5 - Question 33

filename = input("Enter filename: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()
    digits = sum(1 for ch in text if ch.isdigit())
    special = sum(1 for ch in text if not ch.isalnum() and not ch.isspace())
    print("Digits:", digits)
    print("Special characters:", special)
except FileNotFoundError:
    print("File not found.")
