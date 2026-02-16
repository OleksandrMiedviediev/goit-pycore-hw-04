def parse_input(user_input: str):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def add_contact(args: list, contacts: dict):
    if len(args) != 2:
        return "Invalid input data."

    name, phone = args
    if contacts.get(name) != None:
        reassing_check = input(f"Contact {name} already exists, do you want to overwrite? Y/N >>> ").strip().lower()
        if reassing_check == "y":
            contacts[name] = phone
            return "Contact updated."
        else:
            return "Skipped updating contact"

    contacts[name] = phone
    return "Contact added."


def change_contact(args: list, contacts: dict):
    if len(args) != 2:
        return "Invalid input data."

    name, phone = args
    if contacts.get(name):
        contacts[name] = phone
        return "Contact updated."
    else:
        return f"Contact {name} is not in the list, use 'add' command to create."


def show_phone(args: list, contacts: dict):
    if len(args) != 1:
        return "Invalid input data."

    name = args[0]
    if contacts.get(name) != None:
        return f"{name}'s phone number is {contacts[name]}"
    else:
        return f"{name} is not in the contacts list."


def show_all(contacts: dict):
    if contacts.items():
        print(">>>>>")
        for key, value in contacts.items():
            print(f"name: {key}, phone: {value}")
        print("<<<<<")
    else:
        print("Contacts list is empty.")