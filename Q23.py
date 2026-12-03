# Assignment 5 - Question 23

filename = input("Enter filename: ")
text = input("Enter text to append: ")
with open(filename, "a", encoding="utf-8") as file:
    file.write(text + "\n")
print("Data appended.")
