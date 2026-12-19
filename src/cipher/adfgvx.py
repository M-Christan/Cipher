
from src.utils import format_message
from src.constants import ADFGVX_TABLE, ADFGVX_MATCHES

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
