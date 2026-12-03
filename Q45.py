# Assignment 5 - Question 45

import os
directory = input("Enter new directory name: ")
try:
    os.mkdir(directory)
    print("Directory created.")
except FileExistsError:
    print("Directory already exists.")
