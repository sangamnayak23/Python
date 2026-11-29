# Username Generator using python programming language 

name = input("Enter your name: ")
birth_year = input("Enter your birth year: ")

username = name.lower().replace(" ", "") + birth_year

print("Your username is:", username)