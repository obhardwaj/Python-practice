contacts={}
def add_contact(contacts):
    name=input("Enter Name: ")
    if name in contacts:
        print("Contact already exists.")
        return
    else:
        phone=input("Enter Phone Number: ")
        email=input("Enter Email: ")
        contacts[name]={'phone':phone,'email':email}
        print("Contact added successfully.")
        
def viewAll():
    for name, info in contacts.items():
        print(f"Name: {name}, Phone: {info['phone']}, Email: {info['email']}")
        
def searchContact(name):
    if name in contacts:
        info=contacts[name]
        print(f"Name: {name}, Phone: {info['phone']}, Email: {info['email']}")
    else:
        print("Contact not found.")
        
def updateContact(name):
    if name in contacts:
        phone=input("Enter new Phone Number: ")
        email=input("Enter new Email: ")
        contacts[name]={'phone':phone,'email':email}
        print("Contact updated successfully.")
    else:
        print("Contact not found.")
        
while True:
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Exit")
    choice=input("Enter your choice: ")
    if choice=='1':
        add_contact(contacts)
    elif choice=='2':
        viewAll()
    elif choice=='3':
        name=input("Enter name to search: ")
        searchContact(name)
    elif choice=='4':
        break
    else:
        print("Invalid Choice. Please try again.")