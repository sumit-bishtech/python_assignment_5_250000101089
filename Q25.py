# Assignment 5 - Question 25

filename = input("Enter filename: ")
with open(filename, "w+", encoding="utf-8") as file:
    file.write("Written using w+ mode.")
    file.seek(0)
    print(file.read())
