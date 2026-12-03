# Assignment 5 - Question 13

lines = ["First line\n", "Second line\n", "Third line\n"]
with open("lines.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)
print("Lines written to lines.txt")
