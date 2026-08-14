
from utilities import format_message, create_table
from .polybe import polybe_cipher

def bifid_cipher(message, key):
    """This function will encrypt message using bifid cipher"""

    result = []

    message = format_message(message)

    tables = create_table(key) # Create a table from the keyword

    coords = polybe_cipher(message, tables) # Get the coordinate of each letter

    i = 0
    split_coords = []
    while i < len(coords): # Split each coordinate
        split_coords.append(message[i] + message[i + 1])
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
