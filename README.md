
# Cipher

This project is a collection of classical ciphers. Users can encrypt or decrypt messages using any of the available cipher.

Currently, the project includes 11 ciphers.

## Features

- This project combines various classical cipher

- Each cipher follows its own rule

- Encryption and decryption are available for each cipher

- Ability to decrypt messages encrypted by another program, if the required information for the decryption is known

---

## Implemented Ciphers

- Ceasar cipher

- Atbash cipher

- Vigenere cipher

- Affine cipher

- Phone cipher

- Morse code

- Polybius cipher

- Baconian cipher

- Playfair cipher

- ADFGVX cipher

- Bifid cipher

The Phone cipher is not a classical cipher. It is based on the digits of the mobile phone keypad and the letters associated with each digit.

**NB:** During the Playfair's decryption there may be a `X` or `Q` character added between or in the end of the message:
- The X character added in the middle of the message is always putted between two same character who is following each other from the original message.

- The X character added in the end of the decrypted message is just putted there in accordance of the number of character in the original message.

- The Q character is added between two `x` character who is following each other. So Q is used to separate them.

*Please ignore just those `X` or `Q` character if it's not supposed to be there.*

---

## How It Works

The program will asks you which cipher you want to use.

After, it asks if you want to encrypt or decrypt a message.

Each cipher ask the user for a message to encrypt or decrypt and, when required, for the corresponding key.

After encrypting or decrypting a message, the program will ask if you want to continue using the selected cipher or return to the main menu and choose choose another cipher.

---

## Installation

Clone the repository

```bash
git clone https://github.com/M-Christan/cipher.git
```

Move into the repository

```bash
cd cipher
```

Run the program

```
python main.py
```

No additional packages or installation are required.

---

## Project Structure

```text
cipher/
|
|--- main.py
|--- LICENSE
|--- README.md
|
|--- one_file/
|    |--- one_file.py
|    |--- README.md
|
|--- Screenshot/
|    |--- Screenshot-1.png
|    |--- Screenshot-2.png
|    |--- Screenshot-3.png
|    |--- Screenshot-4.png
|    |--- Screenshot-5.png
|    |--- Screenshot-6.png
|
|--- src/
     |--- constants.py
     |--- logo.py
     |
     |--- cipher/
     |    |--- __init__.py
     |    |--- adfgvx.py
     |    |--- affine.py
     |    |--- atbash.py
     |    |--- baconian.py
     |    |--- bifid.py
     |    |--- cesar.py
     |    |--- morse.py
     |    |--- phone.py
     |    |--- playfair.py
     |    |--- polybe.py
     |    |--- vigenere.py
     |
     |--- utils/
          |--- __init__.py
          |--- cipher_enum.py
          |--- format_string.py
          |--- menu.py
          |--- table.py
          |--- user_input.py
          |--- verify_prime_number.py
```

---

## Limitations

- No graphical user interface (GUI)

- Punctuation is not supported by every cipher

- Some ciphers do not support digits

---

## License

This project is under MIT License.

Feel free to use, modify, and distribute this project in accordance with the license terms.

See the `LICENSE` file for more information.
