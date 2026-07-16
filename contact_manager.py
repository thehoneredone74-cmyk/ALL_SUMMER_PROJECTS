contact = {}


def add_contact():
    name = input("Enter a name: ")
    if name in contact:
        print("Contact already exists! ")
    else:
        phone = int(input("Enter the phone number: "))
        email = input("Enter the email: ").strip()
        address = input("Enter the address: ").strip()
    contact[name] = {"phone": (phone), "email": (
        email), "address": (address), "tag": set()}
    print("Contact added!")


def view_contact():
    name = input("Enter a name: ")
    if name not in contact:
        print("Contact not found!")
    else:
        details = contact[name]  
        print(
            f"NAME: {name} | PHONE: {details['phone']} | EMAIL: {details['email']} | ADDRESS: {details['address']} | TAG: {details['tag']}")


def update_contact():
    name = input("Enter a name: ")
    if name not in contact:
        print("Contact not found!")
    else:
        update_what = input(
            "what do you want to update (phone/email/address)?: ").strip()
        update_to = input(f"Enter the new {update_what} : ")

        if update_what == "phone" or update_what == "PHONE" or update_what == "Phone":
            int(update_to)
            contact[name]["phone"] = update_to
        elif update_what == "email" or update_what == "EMAIL" or update_what == "Email":
            contact[name]["email"] = update_to
        elif update_what == "address" or update_what == "ADDRESS" or update_what == "Address":
            contact[name]["address"] = update_to

        else:
            print("Invalid choice please choose 'phone','email' or 'address'")

        print("Contact updated!")


def delete_contact():
    name = input("Enter a name: ")
    if name not in contact:
        print("Contact not found!")
    else:
        contact.pop(name)

        print("Contact deleted!")


def search_contacts():
    result = []
    name = input("Enter the name you want to search: ")
    if name in contact:
        result.append(name)
    if result:
        print(result)
    else:
        print("No result found!")


def add_tag():
    name = input("Enter a name: ")
    if name not in contact:
        print("Contact not found!")
    else:
        tag_asked = input("Enter the tag you want to this contact: ")
        contact[name]["tag"] = tag_asked
        print("Tag added!")


def display_all():
    if not contact:
        print("No contact found: ")
    else:
        print("======== ALL CONTACTS ========")
        for name, details in contact.items():

            phone = details["phone"]
            email = details["email"]
            address = details["address"]
            tag = details["tag"]
            print(f" {name} :\n")
            print(f"      PHONE:{phone}\n")
            print(f"      EMAIL: {email}\n")
            print(f"      ADDRESS: {address}\n")
            print(f"      TAG: {tag}")


def menu():
    print("=== CONTACT BOOK MANAGER ===")
    print("1. Add contact")
    print("2. View contact")
    print("3. Update contact")
    print("4. Delete contact")
    print("5. Search contacts")
    print("6. Add tag")
    print("7. Display all contacts")
    print("8. Exit")


print("WELCOME TO THE CONTACT MANAGER PROGRAM!!")
while True:
    menu()

    choice = input("Please enter your choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contact()
    elif choice == "3":
        update_contact()
    elif choice == "5":
        search_contacts()
    elif choice == "4":
        delete_contact()
    elif choice == "6":
        add_tag()
    elif choice == "7":
        display_all()
    elif choice == "8":
        print("\N{WAVING HAND SIGN}")
        break
    else:
        print("invalid choice!")
