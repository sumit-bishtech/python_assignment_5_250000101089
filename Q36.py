# Assignment 5 - Question 36

filename = input("Enter filename: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        words = file.read().split()
    if words:
        print("Longest word:", max(words, key=len))
    else:
        print("File is empty.")
except FileNotFoundError:
    print("File not found.")
