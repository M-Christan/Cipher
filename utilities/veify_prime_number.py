
import math

def is_prime_number(number):
    """This function will verify if a number is a primary number or not"""

    if number < 2:
        return False

    for x in range(2, int(math.sqrt(number) + 1)): # Veify if the number can be divised with a number less or equal to the square root of the number
        if number % x == 0:
            return False

    return True
