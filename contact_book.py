import json
import os

CONTACTS_FILE = "contacts.json"

def load_contacts():
    if not os.path.exists(CONTACTS_FILE):
        return {}
    with open(CONTACTS_FILE, "r") as f:
        return json.load(f)

def save_contacts(contacts):
    with open(CONTACTS_FILE, "w") as f:
        json.dump(contacts, f, indent=4)

def add_contact(contacts):
    name = input("Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    if name in contacts:
        print("Contact already exists.")
        return
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    contacts[name] = {"phone": phone, "email": email}
    print("Contact added.")

def view_all(contacts):
    if not contacts:
        print("No contacts.")
        return
    for name, info in contacts.items():
        print(f"{name} - Phone: {info['phone']}, Email: {info['email']}")

def search_contact(contacts):
    query = input("Search name: ").strip().lower()
    found = False
    for name, info in contacts.items():
        if query in name.lower():
            print(f"{name} - Phone: {info['phone']}, Email: {info['email']}")
            found = True
    if not found:
        print("No match.")

def edit_contact(contacts):
    name = input("Name of contact to edit: ").strip()
    if name not in contacts:
        print("Not found.")
        return
    new_name = input(f"New name ({name}): ").strip()
    new_phone = input(f"New phone ({contacts[name]['phone']}): ").strip()
    new_email = input(f"New email ({contacts[name]['email']}): ").strip()
    final_name = new_name if new_name else name
    final_phone = new_phone if new_phone else contacts[name]["phone"]
    final_email = new_email if new_email else contacts[name]["email"]
    if final_name != name:
        if final_name in contacts:
            print("New name already exists. Edit cancelled.")
            return
        del contacts[name]
    contacts[final_name] = {"phone": final_phone, "email": final_email}
    print("Contact updated.")

def delete_contact(contacts):
    name = input("Name to delete: ").strip()
    if name in contacts:
        del contacts[name]
        print("Deleted.")
    else:
        print("Not found.")

def main():
    contacts = load_contacts()
    while True:
        print("\n1. Add  2. View  3. Search  4. Edit  5. Delete  6. Exit")
        choice = input("Choose: ")
        if choice == "1":
            add_contact(contacts)
            save_contacts(contacts)
        elif choice == "2":
            view_all(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            edit_contact(contacts)
            save_contacts(contacts)
        elif choice == "5":
            delete_contact(contacts)
            save_contacts(contacts)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()