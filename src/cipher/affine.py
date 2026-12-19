
from src.utils import format_message
from src.constants import ALPHABET, ASCII_A

def affine_cipher(message, keys, decipher = False):
    """This function will encryptand decrypt message using affine cipher"""

    result = []
    a = keys[0]
    b = keys[1]

    message = format_message(message)

    if decipher:
        for x in range(26): # This block will get the value of A in the decryption formula
            if (a * x % ALPHABET) == 1:
                a = x
        
                if x > 1:
                    break
        b = (-b * a) % ALPHABET

    for letter in message: # This block will apply the formula of affine cipher to get the new letter
        range_letter = ord(letter) - ASCII_A

        range_with_key = (a * range_letter) + b

        new_letter = chr((range_with_key % ALPHABET) + ASCII_A)

        result.append(new_letter)


    return "".join(result)
