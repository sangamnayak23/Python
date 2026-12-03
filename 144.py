# Multiplication Quiz using python programming language 

import random

num1 = random.randint(1, 10)
num2 = random.randint(1, 10)

print("Solve the multiplication question:")
answer = int(input(f"{num1} x {num2} = "))

if answer == num1 * num2:
    print("Correct answer! 🎉")
else:
    print("Wrong answer!")
    print("Correct answer:", num1 * num2)