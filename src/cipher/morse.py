
import re

from src.utils import format_message
from src.constants import MORSE_CODE

def morse_cipher(message):
    """This function will encrypt the message into morse"""

    result = []

    message = format_message(message, True)

    for letter in message: # This block will get the morse code of each letter in the MORSE_CODE dictionary
        if letter in MORSE_CODE:
            result.append(MORSE_CODE[letter])

    return " ".join(result)


def morse_decipher(message):
    """This function will decrypt the morse code into plain-text message"""

    result = []
    splitted_message = message.strip().split(" ")
    final_splitted_message = []

    invalid_character = []

    for character in splitted_message: # This block will remove the empty character in the list and check if the character is valid
        if character and re.match(r"^[\.-]+$", character):
            final_splitted_message.append(character)

        if (not re.match(r"^[\.-]+$", character) and not character == "") or (re.match(r"^[\.-]+$", character) and len(character) > 5):
            invalid_character.append(character)

    for letter in final_splitted_message: # This block will get the letter with the morse code in the MORSE_CODE dictionary
        for index in MORSE_CODE:
            if letter == MORSE_CODE[index]:
                result.append(index)

    if invalid_character:
        print(f"Some character(s) cannot be decrypted in morse code: {", ".join(invalid_character)}")

    return "".join(result)
