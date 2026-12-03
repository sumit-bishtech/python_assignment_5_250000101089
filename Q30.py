# Assignment 5 - Question 30

file = open("close_demo.txt", "w", encoding="utf-8")
file.write("Testing close method.")
file.close()
print("Is file closed?", file.closed)
