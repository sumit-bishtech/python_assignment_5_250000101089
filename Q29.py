# Assignment 5 - Question 29

filename = input("Enter filename: ")
position = int(input("Enter starting position: "))
try:
    with open(filename, "r", encoding="utf-8") as file:
        file.seek(position)
        print(file.read())
except (FileNotFoundError, ValueError):
    print("File not found or invalid position.")
