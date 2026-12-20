
import re
import sys
import enum
import os
import math

CIPHER_LOGO = r'''
  ____      ____  _               
 / ___|    |  _ \| |__   ___ _ __ 
| |   _____| |_) | '_ \ / _ \ '__|
| |__|_____|  __/| | | |  __/ |   
 \____|    |_|   |_| |_|\___|_|    
'''


PHONE_DIGITS = {"2" : ["A", "B", "C"], "3" : ["D", "E", "F"],
                "4" : ["G", "H", "I"], "5" : ["J", "K", "L"], "6" : ["M", "N", "O"],
                "7" : ["P", "Q", "R", "S"], "8" : ["T", "U", "V"], "9" : ["W", "X", "Y", "Z"]}

MORSE_CODE = {"A" : ".-", "B" : "-...", "C" : "-.-.", "D" : "-..", "E" : ".", "F" : "..-.",
              "G" : "--.", "H" : "....", "I" : "..", "J" : ".---", "K" : "-.-", "L" : ".-..",
              "M" : "--", "N" : "-.", "O" : "---", "P" : ".--.", "Q" : "--.-", "R" : ".-.",
              "S" : "...", "T" : "-", "U" : "..-", "V" : "...-", "W" : ".--", "X" : "-..-",
              "Y" : "-.--", "Z" : "--..",
              "0" : "-----", "1" : ".----", "2" : "..---",
              "3" : "...--..", "4" : "....-", "5" : ".....",
              "6" : "-....", "7" : "--...", "8" : "---..", "9" : "----."}

POLYBE_TABLE = [
        ["A", "B", "C", "D", "E"],
        ["F", "G", "H", "I", "K"],
        ["L", "M", "N", "O", "P"],
        ["Q", "R", "S", "T", "U"],
        ["V", "W", "X", "Y", "Z"]
        ]

BACONIAN_CODE = {"A" : "AAAAA", "B" : "AAAAB", "C" : "AAABA", "D" : "AAABB", "E" : "AABAA",
                  "F" : "AABAB", "G" : "AABBA", "H" : "AABBB", "I" : "ABAAA", "J" : "ABAAB",
                  "K" : "ABABA", "L" : "ABABB", "M" : "ABBAA", "N" : "ABBAB", "O" : "ABBBA",
                  "P" : "ABBBB", "Q" : "BAAAA", "R" : "BAAAB", "S" : "BAABA", "T" : "BAABB",
                  "U" : "BABAA", "V" : "BABAB", "W" : "BABBA", "X" : "BABBB", "Y" : "BBAAA",
                  "Z" : "BBAAB"}

ADFGVX_TABLE = [['W', 'Z', 'F', 'K', 'T', 'U'],
                ['C', 'L', 'Q', 'R', 'J', 'A'],
                ['H', 'Y', 'X', 'I', 'M', 'G'],
                ['V', 'D', 'O', 'E', 'N', 'B'],
                ['P', 'S', '9', '4', '2', '1'],
                ['8', '3', '7', '0', '5', '6']]

ADFGVX_MATCHES = {"0": "A", "1": "D", "2": "F", "3": "G", "4": "V", "5": "X"}

ATBASH_DIGITS = {"0": "9", "1": "8", "2": "7",
                 "3": "6", "4": "5", "5": "4",
                 "6": "3", "7": "2", "8": "1", "9": "0"}

ALPHABET = 26
ASCII_A = 65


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


def format_message(message, Keep_digits = False):
    """This function will remove space(s) from message and set it uppercase"""

    message = message.replace(" ", "")

    final_message = []

    for letter in message:
        if letter.isalpha():
            final_message.append(letter)

        if letter.isdigit():
            if Keep_digits:
                final_message.append(letter)

    message = "".join(final_message)

    return message.upper()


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


def create_table(key):
    """This function will create matrix table from keyword"""

    key = key.upper()
    table = []
    final_table = [["*"] * 5 for _ in range(5)] # This is the matrix for the final table
    
    for letter in key: # To put each letter in key into the table
        if letter not in table:
            table.append(letter)
    
    for letter in range(65, 91): # To put the rest of the alphabet letter in the table
        if chr(letter) == "J":
            continue
        if chr(letter) not in table:
            table.append(chr(letter))

    i = 0
    while i < len(table): # Tu place each lettet in the matrix
        for row in range(5):
            for column in range(5):
                final_table[row][column] = table[i]
                i += 1

    return final_table


def enter_message():
    """This function will asks the message to encrypt or decrypt"""

    while True:
        message = input("Enter the message:\n> ")

        if not message:
            print("Message cannot be empty")

        else:
            break
    
    return message


def entry(possible_entry):
    """This function will manages the entry of the user"""
    while True:
        choice = input("--> ").strip()

        if choice not in possible_entry:
            print("Wrong entry")

        else:
            break
    
    return choice


def enter_shift():
    """This function ask the shift used by Cesar cipher"""

    while True:
        shift = input("Enter the shift for the encryption: ")

        if shift.isdigit():
            shift = int(shift)
            if shift <= 0:
                print("Shift can't be less or equal than 0")
            else:
                break

        elif not shift:
            shift = 0
            break

        else:
            print("Wrong Entry")

    return shift


def enter_string_key():
    """This function will asks a string key for encryption"""

    while True:
        key = input("Enter the key: ").strip()

        if not key:
            print("Key cannot be empty")
            continue

        if " " in key:
            print("Key cannot contain space")
            continue

        if key.isalpha():
            break

        else:
            print("Key can contains only literals characters")

    return key.upper()


def enter_digits_key(prompt_message):
    """This function will asks a digits key for encryption"""

    while True:
        number = input(prompt_message + ": ")

        if not number:
            print("A value cannot be empty")
            continue

        try:
            number = int(number)

        except ValueError:
            print("Wrong Entry")

        else:
            break

    return number


def is_prime_number(number):
    """This function will verify if a number is a primary number or not"""

    if number < 2:
        return False

    for x in range(2, int(math.sqrt(number) + 1)): # Veify if the number can be divised with a number less or equal to the square root of the number
        if number % x == 0:
            return False

    return True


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


def bifid_cipher(message, key):
    """This function will encrypt message using bifid cipher"""

    result = []

    message = format_message(message)

    tables = create_table(key) # Create a table from the keyword

    coords = polybe_cipher(message, tables) # Get the coordinate of each letter

    i = 0
    split_coords = []
    while i < len(coords): # Split each coordinate
        split_coords.append(coords[i] + coords[i + 1])
        i += 2

    rows = ""
    columns = ""
    for coord in split_coords: # Separate the rows and the coluns in the coordinate
        rows += coord[0]
        columns += coord[1]

    sum_coords = rows + columns # Add the column coordinate at the next of the row coordinate

    crypted_coords = []

    i = 0
    while i < len(sum_coords): # Split the sum two by two
        crypted_coords.append(sum_coords[i] + sum_coords[i + 1])
        i += 2

    for coord in crypted_coords: # Transform the splitted form into a new letter
        result.append(tables[int(coord[0]) - 1][int(coord[1]) - 1])

    return "".join(result)


def bifid_decipher(message, key):
    """This function will decrypt message from bifid cipher to a plain-text message"""

    result = []

    message = format_message(message)

    tables = create_table(key) # Create the table from the keyword

    coords = polybe_cipher(message, tables) # Get the coordinate of each letter

    coords = coords.replace(" ", "") # Split each coordinate

    rows = []
    columns = []

    i = 0
    while i < len(coords): # This block will separate the coordinate in two to get the rows and columns' coordinate
        if i < len(coords) / 2:
            rows.append(coords[i])

        else:
            columns.append(coords[i])

        i += 1

    n = 0
    while n < len(rows): # This block will transform every coordinate into the decrypted letter
        result.append(tables[int(rows[n]) - 1][int(columns[n]) - 1])
        n += 1

    return "".join(result)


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


def polybe_cipher(message, table):
    """This function will encrypt message using polybe cipher"""

    result = []

    message = format_message(message)

    for character in message: # This block will get the coordinate of each letter in the POLYBE_TABLE
        if character == "J":
            character = "I"
        for row, value in enumerate(table):
            for column, letter in enumerate(value):
                if character == letter:
                    result.append(str(row + 1) + str(column + 1))

    return "".join(result)


def polybe_decipher(message):
    """This function will decrypt message from polibe cipher to a plain-text message"""

    result = []

    message = format_message(message, True)

    i = 0
    splitted_message = []
    while i < len(message):
        splitted_message.append(message[i] + message[i + 1])
        i += 2
    
    final_splitted_message = []

    for character in splitted_message:
        if character:
            final_splitted_message.append(character)

    invalid_character = []
    wrong_coord = []

    for number in final_splitted_message: # This block will check if the coordinate is valid and get the letter in the POLYBE_TABLE with the coordinate
        if len(number) == 2 and number.isdigit():
            if int(number[0]) > 5 or int(number[1]) > 5 or int(number[0]) <= 0 or int(number[1]) <= 0:
                wrong_coord.append(number)
                continue

            for row, value in enumerate(POLYBE_TABLE):
                for column, letter in enumerate(value):
                    if str(row) == str(int(number[0]) - 1) and str(column) == str(int(number[1]) - 1):
                        result.append(letter)

        else:
            invalid_character.append(number)

    if invalid_character:
        print(f"Some character(s) cannot be decrypted: {", ".join(invalid_character)}")

    if wrong_coord:
        print(f"There is some invalid digits: {", ".join(wrong_coord)}.\nEvery single digit should be between 1 and 5")

    return "".join(result)


def playfair_cipher(message, key, decipher = False):
    """This function will encrypt and decrypt message using playfair cipher"""

    result = []
    direction = -1 if decipher else 1 # This variable is used for the letters in the same row or column in the matrix

    key = key.upper()
    key = key.replace("J", "I")

    message = format_message(message)
    message = message.replace("J", "I")

    final_table = create_table(key) # To create the matrix

    pair_of_message = [] # It will stock the pair of message, splitted in two characters

    n = 0
    while n < len(message): # This block will arrange correctly the couple of message in respecting the rules of playfair
        if message[n].isalpha():
            if n + 1 < len(message) and message[n + 1].isalpha():
                if message[n] == message[n + 1] and message[n] != "X": # if two same letters is supposed to be in couple
                    pair_of_message.append(message[n] + "X") # The letters will be separed by 'X' character
                    n += 1
                elif message[n] == "X" and message[n + 1] == "X": # if the two same letter who supposed to be in couple is 'X'
                    pair_of_message.append(message[n] + "Q") # The letter will be separated by 'Q' character
                    n += 1
                else:
                    pair_of_message.append(message[n] + message[n + 1]) # If the letters are in a differents row and differents column
                    n += 2
            else:
                if message[n] == "X":
                    pair_of_message.append(message[n] + "Q") # if the last letter which has no couple is 'X', it will be coupled with 'Q' character
                    n += 1
                else:
                    pair_of_message.append(message[n] + "X") # if the the last letter has no couple, it will be coupled with 'X' character
                    n += 1  

        else:
            n += 1

    coords = [] # This will get the coordonaion of each letter in from the matrix
    for pair in pair_of_message:
        for row, value in enumerate(final_table):
            for column, letter in enumerate(value):
                if pair[0] == letter: # It will get the coordination of the dirst lettet in the couple
                    coord1 = (row, column)
                if pair[1] == letter: # It will get the coordination of the second letter in the couple
                    coord2 = (row, column)
        coords.append([coord1, coord2])

    crypted_coords = []
    for coord in coords: # This block will apply the rules of playfair of encrypt the messge
        if coord[0][0] == coord[1][0]: # if the couple of letter are in the same row
            row = coord[0][0]
            col1 = (coord[0][1] + direction) % 5
            col2 = (coord[1][1] + direction) % 5
            crypted_coords.append([(row, col1), (row, col2)])

        elif coord[0][1] == coord[1][1]: # If the couple of letter are in the same column
            col = coord[0][1]
            row1 = (coord[0][0] + direction) % 5
            row2 = (coord[1][0] + direction) % 5
            crypted_coords.append([(row1, col), (row2, col)])

        else: # If the couple of letter are not in the same row and not in the same column
            crypted_coords.append([(coord[0][0], coord[1][1]), (coord[1][0], coord[0][1])])

    for combination in crypted_coords: # This block will transform the encrypted coordonates into characters
        for letter in combination:
            result.append(final_table[letter[0]][letter[1]])

    return "".join(result)


def adfgvx_cipher(message, key_word):
    """This function will encrypt message using ADFGVX cipher"""

    key = []
    
    i = 0
    for letter in key_word: # To format the key with his numero of appear
        key.append(letter + str(i))
        i += 1
    
    result = []
    message = format_message(message)
    
    coord_chars = [] # This will get the coordinate of each letter
    
    for character in message: # This block will get that coordonate and put them into coord_chars' list
        for row, value in enumerate(ADFGVX_TABLE):
            for column, letter in enumerate(value):
                if letter == character.upper():
                    coord_chars.append([str(row), str(column)])

    i = 0
    while i < len(coord_chars): # This block will set every coordinate into ADFGVX characters
        for index in ADFGVX_MATCHES:
            if coord_chars[i][0] == index:
                coord_chars[i][0] = ADFGVX_MATCHES[index]
    
            if coord_chars[i][1] == index:
                coord_chars[i][1] = ADFGVX_MATCHES[index]
    
        i += 1
    
    string_result = []
    for row in coord_chars:
        string_result.append("".join(row))
    
    first_encryption = "".join(string_result) # This variable will stock every coordinate into a string form
    
    coef = len(first_encryption) // len(key) # This variable will define the number of row in the matrix
    if len(first_encryption) % len(key) != 0:
        coef += 1
    
    crypted_list = [[""] * len(key) for _ in range(coef)] # This is the matrix
    
    x = 0
    y = 0
    z = 0
    while x < coef: # This block will stock every ADFGVX coordinate into the matrix
        while y < len(key):
            if z < len(first_encryption):
                crypted_list[x][y] = first_encryption[z]
            z += 1
            y += 1
        y = 0
        x += 1
    
    dictionary = {}
    for letter in key:
        dictionary[letter] = ""
    
    i = 0
    while i < len(key): # This block will stock coordinate column by column into dictionary variable
        for row in crypted_list:
            dictionary[key[i]] += row[i]
    
        i += 1
    
    key.sort()
    rearanged_dict = {}
    
    for letter in key: # This loop will put each column from matrix into rearanged_dict variable in respecting the alphabetic suite of key
        rearanged_dict[letter] = dictionary[letter]
    
    for key in rearanged_dict: # This loop will get every value in the rearanged_dict value and put them in the result
        result.append(rearanged_dict[key])
    
    return "".join(result)


def adfgvx_decipher(message, key_word):
    """This message will decrypt message from ADFGVX to a plain-text message"""

    result = []
    
    key = []
    
    i = 0
    for letter in key_word: # To format the key with his numero of appear
        key.append(letter + str(i))
        i += 1
    
    message = format_message(message)
    
    coef = len(message) // len(key) # This variable will define the number of row in the matrix
    if len(message) % len(key) != 0:
        coef += 1
    
    decrypted_matrix = [[""] * len(key) for _ in range(coef)] # This is the matrix
    
    x = 0
    y = 0
    z = 0
    m = len(key) - 1
    rest = (len(key) - (len(message) % len(key))) if (len(message) % len(key) != 0) else 0 # The rest variable is the  umber of blank in the last row of the matrix
    
    while x <= m: # This loop will put '*' character in the matrix and put 'Y' character if the place should be a blank
        while y < coef:
            if rest > 0 and y == (coef - 1):
                decrypted_matrix[y][m] = "Y"
                rest -= 1
            else:
                decrypted_matrix[y][m] = "*"
                z += 1
    
            y += 1
        y = 0
        m -= 1
    
    dictionary = {}
    for letter in key:
        dictionary[letter] = ""
    
    i = 0
    while i < len(key): # This block will stock coordinate column by column into dictionary variable
        for row in decrypted_matrix:
            dictionary[key[i]] += row[i]
        i += 1
    
    key.sort()
    rearanged_dict = {}
    for letter in key:
        rearanged_dict[letter] = ""
    
    for ind in dictionary: # This loop will put the value in the dictionary variable into rearanged_dict variable in respecting the alphabetic suite
        rearanged_dict[ind] = dictionary[ind]
    
    y = 0
    z = 0
    for ind in rearanged_dict: # This loop will arange the matrix with the value of rearanged_dict
        for row in decrypted_matrix:
            row[y] = rearanged_dict[ind][z]
            z += 1
        y += 1
        z = 0
    
    m = 0
    n = 0
    while m < len(message): # This loop will change the '*' character with the letter in the message and let the 'Y' character in blank
        for row in decrypted_matrix:
            if row[n] == "*":
                row[n] = message[m]
            else:
                row[n] = ""
                m -= 1
            m += 1
        n += 1
    
    s = 0
    while s < len(key): # This loop will set the value in the dictionary variable with those in the matrx with the message
        dictionary[key[s]] = ""
        for row in decrypted_matrix:
            if not row[s]:
                dictionary[key[s]] += "Y"
            else:
                dictionary[key[s]] += row[s]
        s += 1
    
    a = 0
    b = 0
    for ind in dictionary: # This loop will update the value in the matrix in respecting the appears of letters in the key
        for row in decrypted_matrix:
            if dictionary[ind][b] == "Y":
                row[a] = ""
            else:
                row[a] = dictionary[ind][b]
            b += 1
        a += 1
        b = 0
    
    decrypted_string = ""
    for row in decrypted_matrix: # This loop will get the value in every row of the matrix
        decrypted_string += "".join(row)
    
    decrypted_list = []
    k = 0
    while k < len(decrypted_string): # This loop wil split the decrypted_string into a list of couple of letter
        decrypted_list.append(decrypted_string[k] + decrypted_string[k + 1])
        k += 2
    
    for combination in decrypted_list: # This loop will get the letter in the ADFGVX table with the coordonate in the splitted list
        for index in ADFGVX_MATCHES:
            if ADFGVX_MATCHES[index] == combination[0]:
                row = index
            if ADFGVX_MATCHES[index] == combination[1]:
                column = index
        result.append(ADFGVX_TABLE[int(row)][int(column)])
    
    return "".join(result)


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

            elif cipher == MORSE:
                print("Separate all morse combination with a space")

                message = enter_message()

                decrypted_message = morse_decipher(message)

                print(f"\nDecrypted message: {decrypted_message}")
                continue

            elif cipher == BACONIAN:
                print("Separate all baconian combination with a space")

                message = enter_message()

                decrypted_message = baconian_decipher(message)

                print(f"\nDecrypted message: {decrypted_message}")
                continue
            
            elif cipher == PLAYFAIR:
                print("There are some X or Q character added between or in the end of the decrypted message.")
                print("See the NB in the README.md file, section Implemented Ciphers for more details")

                message = enter_message()
                key = enter_string_key()

                decrypted_message = playfair_cipher(message, key, True)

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


def run_cipher():
    try:
        main()

        return "RETURN"

    except KeyboardInterrupt:
        print("\nThanks for using this program")
        return "RETURN"
    
    except Exception as e:
        print(f"An error occured: {e}")
        return "RETURN"
