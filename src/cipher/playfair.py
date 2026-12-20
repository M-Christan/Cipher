
from src.utils import format_message
from src.utils import create_table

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
