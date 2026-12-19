# Contact Manager using python programming language 

contacts = {}

name = input("Enter contact name: ")
phone = input("Enter phone number: ")

contacts[name] = phone

print("\nSaved Contact:")
for name, phone in contacts.items():
    print("Name:", name)
    print("Phone:", phone)