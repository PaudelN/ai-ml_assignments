import json


def insertContact(name, email, phone, filepath):
    try:
        with open(filepath, "a") as file:
            file.write(f"{name},{email},{phone}\n")

        print("Contact saved successfully!")

    except Exception as e:
        print(e)


def getContacts(filepath):
    try:
        final_list = []

        with open(filepath, "r") as file:
            file_content = file.read()

        for item in file_content.split("\n"):
            if len(item) < 2:
                continue

            final_list.append(item.split(","))

        return final_list

    except Exception as e:
        print(e)
        return []


def displayContacts(filepath):
    contacts_list = getContacts(filepath)

    if not contacts_list:
        print("No contacts found.")
        return

    for item in contacts_list:
        print(f"Name: {item[0]}")
        print(f"Email: {item[1]}")
        print(f"Phone: {item[2]}")
        print("-------------------")


def searchContact(name, filepath):
    contacts_list = getContacts(filepath)

    for item in contacts_list:
        if item[0].lower() == name.lower():
            print("Contact Found!")
            print(f"Name: {item[0]}")
            print(f"Email: {item[1]}")
            print(f"Phone: {item[2]}")
            return

    print("Contact not found.")


def updateContact(name, filepath):
    final_list = getContacts(filepath)
    found = False

    for item in final_list:
        if item[0].lower() == name.lower():

            item[0] = input("Enter new name: ")
            item[1] = input("Enter new email: ")
            item[2] = input("Enter new phone: ")

            found = True
            break

    if found:
        with open(filepath, "w") as file:
            for item in final_list:
                file.write(f"{item[0]},{item[1]},{item[2]}\n")

        print("Contact updated successfully!")

    else:
        print("Contact not found.")


def deleteContact(name, filepath):
    final_list = getContacts(filepath)

    updated_list = []
    found = False

    for item in final_list:
        if item[0].lower() == name.lower():
            found = True
        else:
            updated_list.append(item)

    if found:
        with open(filepath, "w") as file:
            for item in updated_list:
                file.write(f"{item[0]},{item[1]},{item[2]}\n")

        print("Contact deleted successfully!")

    else:
        print("Contact not found.")


with open("config.json", "r") as file:
    config = json.load(file)

filepath = config.get("filepath")

menu = """
    ------- Contact Saver -------
    -----------------------------
    1. Insert Contacts
    2. Display Contacts
    3. Search Contacts
    4. Update Contacts
    5. Delete Contacts
    6. Exit
    -----------------------------
"""

choice = 0

while choice != 6:

    print(menu)

    choice = int(input("Enter your choice: "))

    if choice == 1:

        name = input("Enter your name: ")
        email = input("Enter your email: ")
        phone = input("Enter your phone: ")

        insertContact(name, email, phone, filepath)

    elif choice == 2:

        displayContacts(filepath)

    elif choice == 3:

        name = input("Enter name to search: ")
        searchContact(name, filepath)

    elif choice == 4:

        name = input("Enter name to update: ")
        updateContact(name, filepath)

    elif choice == 5:

        name = input("Enter name to delete: ")
        deleteContact(name, filepath)

    elif choice == 6:

        print("Thank you for using Contact Saver!")

    else:
        print("Invalid choice!")
