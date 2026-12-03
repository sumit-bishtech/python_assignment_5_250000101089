# Assignment 5 - Question 43

import os
old = input("Enter existing filename: ")
new = input("Enter new filename: ")
if os.path.isfile(old):
    os.rename(old, new)
    print("File renamed.")
else:
    print("File not found.")
