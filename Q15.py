# Assignment 5 - Question 15

text = input("Enter text to append: ")
with open("user_text.txt", "a", encoding="utf-8") as file:
    file.write("\n" + text)
print("Text appended.")
