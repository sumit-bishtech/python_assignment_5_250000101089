# Assignment 5 - Question 20

with open("natural_numbers.txt", "w", encoding="utf-8") as file:
    file.write(" ".join(str(n) for n in range(1, 101)))
print("Numbers 1 to 100 saved.")
