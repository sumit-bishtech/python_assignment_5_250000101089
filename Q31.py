# Assignment 5 - Question 31

filename = input("Enter filename: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read().lower()
    print("Vowels:", sum(1 for ch in text if ch in "aeiou"))
except FileNotFoundError:
    print("File not found.")
