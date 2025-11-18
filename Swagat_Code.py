CONTACTS_FILE = "contacts.txt"

def load_contacts():
    contacts = {}
    try:
        file = open(CONTACTS_FILE, "r")
        for line in file:
            parts = line.strip().split("|")
            if len(parts) == 4:
                name, phone, email, notes = parts
                contacts[name] = {"phone": phone, "email": email, "notes": notes}
        file.close()
    except FileNotFoundError:
        open(CONTACTS_FILE, "w").close()
    return contacts

def save_contacts(contacts):
    file = open(CONTACTS_FILE, "w")
    for name, info in contacts.items():
        file.write(f"{name}|{info['phone']}|{info['email']}|{info['notes']}\n")
    file.close()
def add_contact(contacts):
    name = input("Enter Name: ").strip()
    if name in contacts:
        print("Contact already exists!")
        return
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()
    notes = input("Enter Notes: ").strip()
    contacts[name] = {"phone": phone, "email": email, "notes": notes}
    save_contacts(contacts)
    print("Contact added successfully!")

def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return
    print("\n--- Contact List ---")
    for name, info in contacts.items():
        print(f"Name: {name}\nPhone: {info['phone']}\nEmail: {info['email']}\nNotes: {info['notes']}\n" + "-"*25)

def search_contact(contacts):
    query = input("Enter name, phone, or email to search: ").strip().lower()
    found = False
    for name, info in contacts.items():
        if (query in name.lower() or query in info['phone'].lower() or query in info['email'].lower()):
            print(f"\nFound: {name}\nPhone: {info['phone']}\nEmail: {info['email']}\nNotes: {info['notes']}")
            found = True
    if not found:
        print("No matching contact found.")
def edit_contact(contacts):
    name = input("Enter the name of contact to edit: ").strip()
    if name not in contacts:
        print("Contact not found.")
        return
    print("Leave blank to keep the existing value.")
    phone = input(f"Enter new phone ({contacts[name]['phone']}): ").strip()
    email = input(f"Enter new email ({contacts[name]['email']}): ").strip()
    notes = input(f"Enter new notes ({contacts[name]['notes']}): ").strip()
    if phone: contacts[name]['phone'] = phone
    if email: contacts[name]['email'] = email
    if notes: contacts[name]['notes'] = notes
    save_contacts(contacts)
    print("Contact updated successfully!")

def delete_contact(contacts):
    name = input("Enter the name of contact to delete: ").strip()
    if name in contacts:
        del contacts[name]
        save_contacts(contacts)
        print("Contact deleted successfully!")
    else:
        print("Contact not found.")

def main():
    contacts = load_contacts()
    while True:
        print("\n===== Contact Book =====")
        print("1. Add Contact\n2. View All Contacts\n3. Search Contact\n4. Edit Contact\n5. Delete Contact\n6. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1": add_contact(contacts)
        elif choice == "2": view_contacts(contacts)
        elif choice == "3": search_contact(contacts)
        elif choice == "4": edit_contact(contacts)
        elif choice == "5": delete_contact(contacts)
        elif choice == "6":
            print("Exiting Contact Book. Goodbye!")
            break
        else: print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()