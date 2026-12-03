# Assignment 5 - Question 09

filename = input("Enter filename: ")
word = input("Enter word to search: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            if word.lower() in line.lower():
                print(line, end="")
except FileNotFoundError:
    print("File not found.")
