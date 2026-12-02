# Character Type Checker using python programming language 

char = input("Enter a single character: ")

if len(char) != 1:
    print("Please enter only one character.")
elif char.isalpha():
    print("It is a letter.")
elif char.isdigit():
    print("It is a digit.")
else:
    print("It is a special character.")