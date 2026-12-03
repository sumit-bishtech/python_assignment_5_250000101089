# Assignment 5 - Question 14

text = input("Enter text to store in a file: ")
with open("user_text.txt", "w", encoding="utf-8") as file:
    file.write(text)
print("Text saved.")
