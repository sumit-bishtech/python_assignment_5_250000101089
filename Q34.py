# Assignment 5 - Question 34

filename = input("Enter filename: ")
word = input("Enter word: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        words = file.read().split()
    print("Occurrences:", sum(1 for item in words if item.strip(".,!?;:").lower() == word.lower()))
except FileNotFoundError:
    print("File not found.")
