# Assignment 5 - Question 50

import os
filename = "temporary_demo.txt"
with open(filename, "w", encoding="utf-8") as file:
    file.write("This is a file handling demonstration.")
with open(filename, "r", encoding="utf-8") as file:
    print("File contents:", file.read())
os.remove(filename)
print("File closed automatically and deleted:", not os.path.exists(filename))
