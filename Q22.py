# Assignment 5 - Question 22

filename = input("Enter filename: ")
with open(filename, "w", encoding="utf-8") as file:
    file.write("This file is opened in write mode.")
print("Data written.")
