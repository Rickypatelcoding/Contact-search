import json
import os

filename = 'data.json'
contacts = {}

if os.path.exists(filename):
    with open(filename, 'r') as json_file:
        try:
            contacts = json.load(json_file)
        except json.JSONDecodeError:
            contacts = {}
else:
    contacts = {}

def save_to_json():
    with open(filename, 'w') as json_file:
        json.dump(contacts, json_file, indent=4)

while True:
    print("\n--- Contact Book App ---")
    print("1. Create Contact")
    print("2. View Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Search Contact")
    print("6. Count Contact")
    print("7. Exit")

    try:
        Choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a number.")
        continue

    if Choice == 1:
        name = input("Enter contact name: ")
        if name in contacts:
            print(f'Contact name {name} already exists!')
        else:
            try:
                age = int(input("Enter age: "))
                email = input("Enter email: ")
                mobile = input("Enter phone number: ") 

                if len(mobile) != 10:
                    print("Invalid number! Must be 10 digits.")
                else:
                    contacts[name] = {
                        'age': age, 
                        'email': email, 
                        'mobile': int(mobile)
                    }
                    save_to_json()
                    print(f'Contact {name} created successfully!')
            except ValueError:
                print("Error: Age and Phone must be numbers.")

    elif Choice == 2:
        name = input("Enter contact name to view: ")
        if name in contacts:
            contact = contacts[name]
            print(f"Name: {name}")
            print(f"Age: {contact['age']}")
            print(f"Phone: {contact['mobile']}")
            print(f"Email: {contact['email']}")
        else:
            print("Contact not found!")

    elif Choice == 3:
        name = input("Enter name to update: ")
        if name in contacts:
            try:
                age = int(input("Enter new age: "))
                email = input("Enter new email: ")
                mobile = input("Enter new phone number: ")

                if len(mobile) != 10:
                    print("Invalid number! Must be 10 digits.")
                else:
                    contacts[name] = {
                        'age': age, 
                        'email': email, 
                        'mobile': int(mobile)
                    }
                    save_to_json()
                    print("Contact updated successfully!")
            except ValueError:
                print("Error: Age must be a number.")
        else:
            print("Contact not found!")

    elif Choice == 4:
        name = input("Enter contact name to delete: ")
        if name in contacts:
            del contacts[name]
            save_to_json()
            print(f'Contact {name} deleted successfully.')
        else:
            print("Contact not found!")

    elif Choice == 5:
        search_name = input("Enter contact name to search: ")
        found = False
        for name, details in contacts.items():
            if search_name.lower() in name.lower():
                print(f"Found - Name: {name}, Age: {details['age']}, Phone: {details['mobile']}, Email: {details['email']}")
                found = True
        
        if not found:
            print("No contact found with that name.")

    elif Choice == 6:
        print(f'Total contacts in your book: {len(contacts)}')

    elif Choice == 7:
        print("Goodbye!")
        break

    else:
        print("Invalid input")