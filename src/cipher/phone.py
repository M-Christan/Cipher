
from src.utils import format_message
from src.constants import PHONE_DIGITS

def phone_cipher(message):
    """This function will encrypt the messge as the number in the mobile phone"""
    
    result = []

    message = format_message(message)

    for letter in message: # This block will get the number with the letter in the PHONE_DIGITS dictionary
        for x in PHONE_DIGITS:
            if letter in PHONE_DIGITS[x]:
                result.append(x)
    
    return "".join(result)


def phone_decipher(message):
    """This finction will decrypt the message as the number in the mobile phone, /
    it returns a various of word and users should choose on of them"""

    result = [""]

    for digit in message: # This block will get the letter with the number in the PHONE_DIGITS dictionary
        if digit.isdigit():
            var = PHONE_DIGITS[digit]
            new = []
            for letter in var:# This block will get the letter with the number in the PHONE_DIGITS dictionary
                for x in result: # This block will get the letter with the number in the PHONE_DIGITS dictionary
                    new.append((x + letter).upper())
        else:
            new = []
            for x in result:
                new.append((x + digit).upper())
        
        result = new
    
    result.sort()
    
    return "  ".join(result)
