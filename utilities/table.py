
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
