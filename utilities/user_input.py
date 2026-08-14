
def enter_message():
    """This function will asks the message to encrypt or decrypt"""

    while True:
        message = input("Enter the message:\n> ")

        if not message:
            print("Message cannot be empty")

        else:
            break
    
    return message


def entry(possible_entry):
    """This function will manages the entry of the user"""
    while True:
        choice = input("--> ").strip()

        if choice not in possible_entry:
            print("Wrong entry")

        else:
            break
    
    return choice


def enter_shift():
    """This function ask the shift used by Cesar cipher"""

    while True:
        shift = input("Enter the shift for the encryption: ")

        if shift.isdigit():
            shift = int(shift)
            if shift <= 0:
                print("Shift can't be less or equal than 0")
            else:
                break

        elif not shift:
            shift = 0
            break

        else:
            print("Wrong Entry")

    return shift


def enter_string_key():
    """This function will asks a string key for encryption"""

    while True:
        key = input("Enter the key: ").strip()

        if not key:
            print("Key cannot be empty")
            continue

        if " " in key:
            print("Key cannot contain space")
            continue

        if key.isalpha():
            break

        else:
            print("Key can contains only literals characters")

    return key.upper()


def enter_digits_key(prompt_message):
    """This function will asks a digits key for encryption"""

    while True:
        number = input(prompt_message + ": ")

        if not number:
            print("A value cannot be empty")
            continue

        try:
            number = int(number)

        except ValueError:
            print("Wrong Entry")

        else:
            break

    return number
