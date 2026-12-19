
from src.constants import ASCII_A, ALPHABET
from src.utils import format_message

def cesar_cipher(message, shift=3, decipher = False):
    """This function will encrypt and decrypt message using cesar cipher"""
    
    result = []

    message = format_message(message, True)

    if decipher:
        shift = -shift

    for letter in message: # This block will apply the formula of cesar cipher to get the new letter
        if letter.isalpha():
            shifted_letter = chr((((ord(letter) - ASCII_A) + shift) % ALPHABET) + ASCII_A)

            result.append(shifted_letter)
        
        elif letter.isdigit():
            shifted_letter = str((int(letter) + shift) % 10)

            result.append(shifted_letter)
    
    return "".join(result)

