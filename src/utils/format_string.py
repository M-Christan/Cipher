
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
