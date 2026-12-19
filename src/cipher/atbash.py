
from src.utils import format_message
from src.constants import ASCII_A, ALPHABET, ATBASH_DIGITS

def atbash_cipher(message):
    """This function will encrypt and decrypt message using atbash cipher"""

    result = []

    message = format_message(message, True)

    for letter in message: # This block will apply the formula of atbash cipher to get the new letter
        if letter.isalpha():
            reversed_letter = 25 - ((ord(letter) - ASCII_A) % ALPHABET)
            new_letter = chr(reversed_letter + ASCII_A)

            result.append(new_letter)

        elif letter.isdigit():
            reversed_digit = ATBASH_DIGITS[letter]

            result.append(reversed_digit)

    return "".join(result)
