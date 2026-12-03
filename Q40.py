# Assignment 5 - Question 40

first = input("Enter first filename: ")
second = input("Enter second filename: ")
destination = input("Enter output filename: ")
try:
    with open(first, "r", encoding="utf-8") as f1, open(second, "r", encoding="utf-8") as f2:
        content = f1.read() + "\n" + f2.read()
    with open(destination, "w", encoding="utf-8") as output:
        output.write(content)
    print("Files merged.")
except FileNotFoundError:
    print("One of the input files was not found.")
