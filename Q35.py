# Assignment 5 - Question 35

filename = input("Enter filename: ")
word = input("Enter word to search: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        found = word.lower() in file.read().lower()
    print("Word exists." if found else "Word does not exist.")
except FileNotFoundError:
    print("File not found.")
