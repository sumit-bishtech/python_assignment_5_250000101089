# Assignment 5 - Question 46

import os
directory = input("Enter directory path: ")
if os.path.isdir(directory):
    for name in os.listdir(directory):
        print(name)
else:
    print("Directory not found.")
