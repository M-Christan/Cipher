
import enum

class Cipher(enum.Enum):
    CESAR = "CESAR"
    ATBASH = "ATBASH"
    PHONE = "PHONE"
    VIGENERE = "VIGENERE"
    AFFINE = "AFFINE"
    MORSE = "MORSE"
    POLYBE = "POLYBE"
    BACONIAN = "BACONIAN"
    PLAYFAIR = "PLAYFAIR"
    ADFGVX = "ADFGVX"
    BIFID = "BIFID"

CESAR = Cipher.CESAR.value
ATBASH = Cipher.ATBASH.value
PHONE = Cipher.PHONE.value
VIGENERE = Cipher.VIGENERE.value
AFFINE = Cipher.AFFINE.value
MORSE = Cipher.MORSE.value
POLYBE = Cipher.POLYBE.value
BACONIAN = Cipher.BACONIAN.value
PLAYFAIR = Cipher.PLAYFAIR.value
ADFGVX = Cipher.ADFGVX.value
BIFID = Cipher.BIFID.value
