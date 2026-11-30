# Ticket Price Calculator using python programming language 

age = int(input("Enter your age: "))

if age < 5:
    price = 0
elif age <= 12:
    price = 50
else:
    price = 100

print("Your ticket price is: ₹", price)