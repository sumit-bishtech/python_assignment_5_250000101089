# Assignment 5 - Question 26

filename = input("Enter filename: ")
with open(filename, "a+", encoding="utf-8") as file:
    file.write("Added using a+ mode.\n")
    file.seek(0)
    print(file.read())
