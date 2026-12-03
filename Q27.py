# Assignment 5 - Question 27

with open("pointer_demo.txt", "w+", encoding="utf-8") as file:
    file.write("Python file handling")
    print("Pointer after write:", file.tell())
    file.seek(0)
    print("Pointer after seek:", file.tell())
