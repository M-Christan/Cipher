
import re
import sys

from constants import POLYBE_TABLE
from utilities import CESAR, ADFGVX, AFFINE, ATBASH, MORSE, PHONE, PLAYFAIR, POLYBE, BACONIAN, BIFID, VIGENERE
from utilities import entry, enter_string_key, enter_shift, enter_message, enter_digits_key
from utilities import is_prime_number
from utilities import encrypt_or_decrypt_message, main_menu
from cipher import cesar_cipher
from cipher import phone_decipher, phone_cipher
from cipher import atbash_cipher
from cipher import vigenere_cipher
from cipher import affine_cipher
from cipher import morse_cipher, morse_decipher
from cipher import polybe_cipher, polybe_decipher
from cipher import baconian_cipher, baconian_decipher
from cipher import polybe_cipher, polybe_decipher
from cipher import playfair_cipher
from cipher import adfgvx_cipher, adfgvx_decipher
from cipher import bifid_cipher, bifid_decipher


def menu_for_cipher(cipher):
    """This function manage all the cipher functions"""

    while True:
        encrypt_or_decrypt_message()
        choice = entry(["1", "2", "3"])

        if choice == "1":
            message = enter_message()
            if cipher == CESAR:
                shift = enter_shift()
                if not shift:
                    encrypted_message = cesar_cipher(message)
                else:
                    encrypted_message = cesar_cipher(message, shift)

            elif cipher == ATBASH:
                encrypted_message = atbash_cipher(message)

            elif cipher == VIGENERE:
                key = enter_string_key()
                encrypted_message = vigenere_cipher(message, key)

            elif cipher == AFFINE:
                while True:
                    a = enter_digits_key("Enter the value of A for encryption")
                    if a >= 26:
                        print("A can't be more or equal than 26")
                        continue

                    elif a == 2:
                        print("2 is not accepted as a value of A")
                        continue
                
                    elif not is_prime_number(a):
                        print("A should be a prime number")
                
                    else:
                        break

                b = enter_digits_key("Enter the value of B for encryption")
                encrypted_message = affine_cipher(message, (int(a), int(b)))

            elif cipher == PHONE:
                encrypted_message = phone_cipher(message)

            elif cipher == MORSE:
                encrypted_message = morse_cipher(message)

            elif cipher == POLYBE:
                encrypted_message = polybe_cipher(message, POLYBE_TABLE)

            elif cipher == BACONIAN:
                encrypted_message = baconian_cipher(message)

            elif cipher == PLAYFAIR:
                key = enter_string_key()
                encrypted_message = playfair_cipher(message, key)

            elif cipher == ADFGVX:
                key = enter_string_key()
                encrypted_message = adfgvx_cipher(message, key)

            elif cipher == BIFID:
                key = enter_string_key()
                encrypted_message = bifid_cipher(message, key)

            print(f"\nEncrypted message: {encrypted_message}")


        elif choice == "2":
            if cipher == ADFGVX:                
                while True:
                    message = enter_message()

                    if re.search(r"[^ADFGVXadfgvx]", message):
                        print("Messge to decrypt should contains only ADFGVX characters")
                        continue

                    if len(message) % 2 != 0:
                        print("Maybe it miss a character")
                        continue
            
                    elif message.isalpha():
                        break

                    else:
                        print("Message contains non-literals characters, only literals characters are supported")

                key = enter_string_key()
                decrypted_message = adfgvx_decipher(message, key)

                print(f"\nDecrypted message: {decrypted_message}")
                continue

            elif cipher == POLYBE:
                while True:
                    message = enter_message()
                    if len(message.replace(" ", "")) % 2 != 0:
                        print("Maybe it miss a digit")
                
                    else:
                        break

                decrypted_message = polybe_decipher(message)

                print(f"\nDecrypted message: {decrypted_message}")
                continue

            message = enter_message()

            if cipher == CESAR:
                shift = enter_shift()
                if not shift:
                    decrypted_message = cesar_cipher(message, decipher=True)
                else:
                    decrypted_message = cesar_cipher(message, shift, True)

            elif cipher == ATBASH:
                decrypted_message = atbash_cipher(message)

            elif cipher == VIGENERE:
                key = enter_string_key()
                decrypted_message = vigenere_cipher(message, key, True)

            elif cipher == AFFINE:
                while True:
                    a = enter_digits_key("Enter the value of A used in encryption")
                    if int(a) >= 26:
                        print("A can't be more or equal than 26")
                        continue

                    elif a == 2:
                        print("2 is not accepted as a value of A")
                        continue

                    elif not is_prime_number(int(a)):
                        print("A should be a prime number")

                    else:
                        break

                b = enter_digits_key("Enter the value of B used in encryption")
                decrypted_message = affine_cipher(message, (int(a), int(b)), True)

            elif cipher == PHONE:
                decrypted_message = "\n" + phone_decipher(message)

            elif cipher == MORSE:
                print("Separate all morse combination with a space")
                decrypted_message = morse_decipher(message)

            elif cipher == BACONIAN:
                print("Separate all baconian combination with a space")
                decrypted_message = baconian_decipher(message)

            elif cipher == PLAYFAIR:
                key = enter_string_key()
                decrypted_message = playfair_cipher(message, key, True)

            elif cipher == BIFID:
                key = enter_string_key()
                decrypted_message = bifid_decipher(message, key)

            print(f"\nDecrypted message: {decrypted_message}")

        else:
            break


def main():
    """The main function"""

    while True:

        main_menu()
        choice = entry(["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "99"])

        if choice == "1":
            menu_for_cipher(CESAR)

        elif choice == "2":
            menu_for_cipher(ATBASH)

        elif choice == "3":
            menu_for_cipher(VIGENERE)

        elif choice == "4":
            menu_for_cipher(AFFINE)

        elif choice == "5":
            menu_for_cipher(PHONE)

        elif choice == "6":
            menu_for_cipher(MORSE)

        elif choice == "7":
            menu_for_cipher(POLYBE)

        elif choice == "8":
            menu_for_cipher(BACONIAN)

        elif choice == "9":
            menu_for_cipher(PLAYFAIR)

        elif choice == "10":
            menu_for_cipher(ADFGVX)

        elif choice == "11":
            menu_for_cipher(BIFID)

        else:
            break


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\nThanks for using this program")
        sys.exit()
