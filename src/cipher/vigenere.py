
from src.utils import format_message
from src.constants import ASCII_A, ALPHABET

def vigenere_cipher(message, key="VIGENERE", decipher = False):
    """This function will encrypt and decrypt message using vigenere cipher"""

    result = []

    message = format_message(message)

    keys = key * len(message)

    i = 0
    for letter in message: # This block will apply the formula of vigenere cipher to get the new letter
        key_range = ord(keys[i]) - ASCII_A
        letter_range = ord(letter) - ASCII_A

        if decipher:
            range_with_key = letter_range - key_range
        else:
            range_with_key = letter_range + key_range

        new_letter = chr((range_with_key % ALPHABET) + ASCII_A)

        result.append(new_letter)

        i += 1

    return "".join(result)
