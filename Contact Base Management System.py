
# Contact Base Management System

contacts = {}

def add_contact():
    name = input("Enter name: ")
    mobile = input("Enter mobile: ")
    email = input("Enter email: ")
    contacts[name] = {"mobile": mobile, "email": email}
    print(f"Contact {name} added successfully.\n")

def update_contact():
    old_mobile = input("Enter old mobile number: ")
    new_mobile = input("Enter new mobile number: ")
    for name, info in contacts.items():
        if info["mobile"] == old_mobile:
            contacts[name]["mobile"] = new_mobile
            print(f"Contact {name} updated successfully.\n")
            return
    print("Contact not found.\n")

def list_contacts():
    if not contacts:
        print("No contacts available.\n")
    else:
        print("\n--- Contact List ---")
        for name, info in contacts.items():
            print(f"Name: {name}, Mobile: {info['mobile']}, Email: {info['email']}")
        print()

def delete_contact():
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        print(f"Contact {name} deleted successfully.\n")
    else:
        print("Contact not found.\n")

def update_contact():
    old_number = input("Enter old mobile number: ")
    new_number = input("Enter new mobile number: ")
    
    found = False
    for name, info in contacts.items():
        if info["mobile"] == old_number:
            contacts[name]["mobile"] = new_number
            print(f"Mobile number for {name} updated from {old_number} to {new_number}.\n")
            found = True
            break
    
    if not found:
        print("No contact found with that old number.\n")


def main():
    while True:
        print("Contact Base Management System")
        print("1. Add Contact")
        print("2. Update Contact")
        print("3. List Contacts")
        print("4. Delete Contact")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_contact()
        elif choice == "2":
            update_contact()
        elif choice == "3":
            list_contacts()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
