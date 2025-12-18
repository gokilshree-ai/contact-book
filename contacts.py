contacts = {}

while True:
    name = input("Enter contact name (or exit): ")
    if name == "exit":
        break
    number = input("Enter phone number: ")
    contacts[name] = number

print("Contact Book:")
for name, number in contacts.items():
    print(name, ":", number)
