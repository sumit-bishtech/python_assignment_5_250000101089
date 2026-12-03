# Assignment 5 - Question 19

number = int(input("Enter table number: "))
with open("table.txt", "w", encoding="utf-8") as file:
    for i in range(1, 11):
        file.write(f"{number} x {i} = {number*i}\n")
print("Table saved in table.txt")
