# Assignment 5 - Question 28

with open("seek_demo.txt", "w+", encoding="utf-8") as file:
    file.write("Python Programming")
    file.seek(7)
    print("Pointer position:", file.tell())
    print("Remaining text:", file.read())
