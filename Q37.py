# Assignment 5 - Question 37

filename = input("Enter filename: ")
character = input("Enter starting character: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            if line.startswith(character):
                print(line, end="")
except FileNotFoundError:
    print("File not found.")
