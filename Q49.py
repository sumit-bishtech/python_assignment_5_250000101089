# Assignment 5 - Question 49

import os
old = input("Enter current filename: ")
new = input("Enter new filename: ")
if os.path.isfile(old):
    os.rename(old, new)
    with open(new, "r", encoding="utf-8") as file:
        print(file.read())
else:
    print("File not found.")
