# Assignment 5 - Question 48

import os
path = input("Enter path: ")
print("Exists:", os.path.exists(path))
if os.path.exists(path) and os.path.isfile(path):
    print("Size in bytes:", os.path.getsize(path))
