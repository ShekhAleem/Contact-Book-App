
import json
import os

from ContactExcept import DuplicateContactError, InvalidContactError
from ContactValidation import validate_name, validate_phone, validate_email

FILE_NAME = "contacts.json"


def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


def add_contact():
    name = input("\tENTER NAME: ").strip()
    phone = input("\tENTER PHONE NUMBER: ").strip()
    email = input("\tENTER EMAIL: ").strip()
    address = input("\tENTER ADDRESS: ").strip()

    if not validate_name(name):
        raise InvalidContactError("Invalid Name")

    if not validate_phone(phone):
        raise InvalidContactError("Invalid Phone Number")

    if not validate_email(email):
        raise InvalidContactError("Invalid Email")

    contacts = load_contacts()

    for contact in contacts:
        if contact["phone"] == phone:
            raise DuplicateContactError("Phone Number Already Exists")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("\n\tCONTACT ADDED SUCCESSFULLY!")
    print('                               ')


def view_contacts():
    contacts = load_contacts()

    if not contacts:
        print("\n\tNO CONTACTS AVAILABLE!")
        return

    print("\n" + "=" * 60)
    print("\t\tALL CONTACTS")
    print("=" * 60)

    for contact in contacts:
        print("\n\tNAME    :", contact["name"])
        print("\tPHONE   :", contact["phone"])
        print("\tEMAIL   :", contact["email"])
        print("\tADDRESS :", contact["address"])
        print("-" * 60)


from ContactExcept import ContactNotFoundError


def search_contact():
    contacts = load_contacts()

    search_value = input("\tENTER NAME OR PHONE NUMBER: ").strip()

    found = False

    for contact in contacts:
        if (search_value.lower() in contact["name"].lower()
                or search_value == contact["phone"]):

            print("\n\tCONTACT FOUND!")
            print("\tNAME    :", contact["name"])
            print("\tPHONE   :", contact["phone"])
            print("\tEMAIL   :", contact["email"])
            print("\tADDRESS :", contact["address"])

            found = True
            break

    if not found:
        raise ContactNotFoundError("Contact Not Found")


def update_contact():
    contacts = load_contacts()

    phone = input("\tENTER PHONE NUMBER TO UPDATE: ").strip()

    for contact in contacts:
        if contact["phone"] == phone:

            print("\n\tCONTACT FOUND! ENTER NEW DETAILS")

            print("\n\tCURRENT CONTACT DETAILS")

            print("\tNAME    :", contact["name"])
            print("\tPHONE   :", contact["phone"])
            print("\tEMAIL   :", contact["email"])
            print("\tADDRESS :", contact["address"])

            print("\n\tENTER NEW DETAILS")

            name = input("\tENTER NEW NAME: ").strip()
            new_phone = input("\tENTER NEW PHONE: ").strip()
            email = input("\tENTER NEW EMAIL: ").strip()
            address = input("\tENTER NEW ADDRESS: ").strip()

            if not validate_name(name):
                raise InvalidContactError("Invalid Name")

            if not validate_phone(new_phone):
                raise InvalidContactError("Invalid Phone")

            if not validate_email(email):
                raise InvalidContactError("Invalid Email")

            for other in contacts:
                if other["phone"] == new_phone and other != contact:
                    raise DuplicateContactError("Phone Already Exists")

            contact["name"] = name
            contact["phone"] = new_phone
            contact["email"] = email
            contact["address"] = address

            save_contacts(contacts)

            print("\n\tCONTACT UPDATED SUCCESSFULLY!")
            return

    raise ContactNotFoundError("Contact Not Found")


def delete_contact():
    contacts = load_contacts()

    phone = input("\tENTER PHONE NUMBER TO DELETE: ").strip()

    for contact in contacts:
        if contact["phone"] == phone:

            contacts.remove(contact)
            save_contacts(contacts)

            print("\n\tCONTACT DELETED SUCCESSFULLY!")
            return

    raise ContactNotFoundError("Contact Not Found")


def sort_contacts():
    contacts = load_contacts()

    if not contacts:
        print("\n\tNO CONTACTS AVAILABLE!")
        return

    contacts.sort(key=lambda contact: contact["name"].lower())

    save_contacts(contacts)

    print("\n\tCONTACTS SORTED SUCCESSFULLY!")
    print('                                  ')

    for contact in contacts:
        print("\t", contact["name"], "-", contact["phone"])
