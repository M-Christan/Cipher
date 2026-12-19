
from src.utils import format_message
from src.constants import POLYBE_TABLE

def polybe_cipher(message, table):
    """This function will encrypt message using polybe cipher"""

    result = []

    message = format_message(message)

    for character in message: # This block will get the coordinate of each letter in the POLYBE_TABLE
        if character == "J":
            character = "I"
        for row, value in enumerate(table):
            for column, letter in enumerate(value):
                if character == letter:
                    result.append(str(row + 1) + str(column + 1))

    return "".join(result)


def polybe_decipher(message):
    """This function will decrypt message from polibe cipher to a plain-text message"""

    result = []

    message = format_message(message, True)

    i = 0
    splitted_message = []
    while i < len(message):
        splitted_message.append(message[i] + message[i + 1])
        i += 2
    
    final_splitted_message = []

    for character in splitted_message:
        if character:
            final_splitted_message.append(character)

    invalid_character = []
    wrong_coord = []

    for number in final_splitted_message: # This block will check if the coordinate is valid and get the letter in the POLYBE_TABLE with the coordinate
        if len(number) == 2 and number.isdigit():
            if int(number[0]) > 5 or int(number[1]) > 5 or int(number[0]) <= 0 or int(number[1]) <= 0:
                wrong_coord.append(number)
                continue

            for row, value in enumerate(POLYBE_TABLE):
                for column, letter in enumerate(value):
                    if str(row) == str(int(number[0]) - 1) and str(column) == str(int(number[1]) - 1):
                        result.append(letter)

        else:
            invalid_character.append(number)

    if invalid_character:
        print(f"Some character(s) cannot be decrypted: {", ".join(invalid_character)}")

    if wrong_coord:
        print(f"There is some invalid digits: {", ".join(wrong_coord)}.\nEvery single digit should be between 1 and 5")

    return "".join(result)
