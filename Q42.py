# Assignment 5 - Question 42

import os
filename = input("Enter filename: ")
if os.path.exists(filename):
    print("Name:", os.path.basename(filename))
    print("Absolute path:", os.path.abspath(filename))
    print("Size in bytes:", os.path.getsize(filename) if os.path.isfile(filename) else "Directory")
else:
    print("Path does not exist.")
