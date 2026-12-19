
import re

from src.utils import format_message
from src.constants import BACONIAN_CODE

def baconian_cipher(message):
    """This funtion will encrypt message using baconian cipher"""

    result = []

    message = format_message(message)

    for letter in message: # This block will get the combination of each letter in the BACONIAN_CODE dictionary
        if letter in BACONIAN_CODE:
            for character in BACONIAN_CODE:
                if character == letter:
                    result.append(BACONIAN_CODE[character])

    return " ".join(result)


def baconian_decipher(message):
    """This function will decrypt frome baconian cipher to a plain-text message"""

    result = []

    split_message = message.split(" ")
    final_split_message = []

    invalid_character = []

    for character in split_message: # This block will remove the empty character in the list
        if character:
            final_split_message.append(character)

    for combination in final_split_message:
        if re.search(r"[^abAB]", combination): # This block will check if the combination contains only A and B characters
            invalid_character.append(combination)
            continue

        for index in BACONIAN_CODE: # This block will get the letter with the combination in the BACONIAN_CODE dictionary
            if combination.upper() == BACONIAN_CODE[index]:
                result.append(index)

    if invalid_character:
        print(f"Some character(s) cannot be decrypted: {", ".join(invalid_character)}")

    return "".join(result)
