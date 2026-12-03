# Assignment 5 - Question 44

import os
filename = input("Enter filename to delete: ")
if os.path.isfile(filename):
    os.remove(filename)
    print("File deleted.")
else:
    print("File not found.")
