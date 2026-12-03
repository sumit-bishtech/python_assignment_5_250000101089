# Assignment 5 - Question 24

filename = input("Enter filename: ")
with open(filename, "w", encoding="utf-8") as file:
    file.write("Original text. ")
with open(filename, "r+", encoding="utf-8") as file:
    file.seek(0)
    file.write("Updated")
    file.seek(0)
    print(file.read())
