
import os

from src.logo import CIPHER_LOGO

def encrypt_or_decrypt_message():
    """This is a simple function to display the menu for each cipher"""

    print("\nWhat do you want")
    print("1) Encrypt message")
    print("2) Decrypt message")
    print("3) Return to main menu")


def main_menu():
    """This function display all the cipher available to use"""

    os.system("cls" if os.name == "nt" else "clear")
    print(CIPHER_LOGO)
    print("To ensure the ecryption of the message, spaces and punctuation are not included to the cipher")
    print("Choose one of these cipher below")
    print("1) Ceasar cipher")
    print("2) Atbash cipher")
    print("3) Vigenere cipher")
    print("4) Affine cipher")
    print("5) Phone cipher")
    print("6) Morse code")
    print("7) Polybius cipher")
    print("8) Baconian cipher")
    print("9) Playfair cipher")
    print("10) ADFGVX cipher")
    print("11) Bifig cipher")
    print("99) Exit")
