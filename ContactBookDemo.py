
from ContactMenu import menu

from ContactOperations import (
    add_contact,
    view_contacts,
    search_contact,
    update_contact,
    delete_contact,
    sort_contacts
)

from ContactExcept import (
    ContactNotFoundError,
    DuplicateContactError,
    InvalidContactError
)


while True:
    try:
        menu()

        ch = int(input("ENTER YOUR CHOICE: "))

        match ch:

            case 1:
                try:
                    add_contact()
                except (InvalidContactError, DuplicateContactError) as e:
                    print(e)

            case 2:
                view_contacts()

            case 3:
                try:
                    search_contact()
                except ContactNotFoundError as e:
                    print(e)

            case 4:
                try:
                    update_contact()
                except (ContactNotFoundError, InvalidContactError,
                        DuplicateContactError) as e:
                    print(e)

            case 5:
                try:
                    delete_contact()
                except ContactNotFoundError as e:
                    print(e)

            case 6:
                sort_contacts()

            case 7:
                print("\tTHANK YOU FOR USING CONTACT BOOK!")
                break

            case _:
                print("\tINVALID CHOICE! TRY AGAIN.")

    except ValueError:
        print("\tPLEASE ENTER A VALID MENU NUMBER.")
