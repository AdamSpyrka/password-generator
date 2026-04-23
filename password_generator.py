import random
import string


def build_character_pool(use_lowercase, use_uppercase, use_digits, use_special):
    characters = ""
    required_characters = []

    if use_lowercase:
        characters += string.ascii_lowercase
        required_characters.append(random.choice(string.ascii_lowercase))

    if use_uppercase:
        characters += string.ascii_uppercase
        required_characters.append(random.choice(string.ascii_uppercase))

    if use_digits:
        characters += string.digits
        required_characters.append(random.choice(string.digits))

    if use_special:
        characters += string.punctuation
        required_characters.append(random.choice(string.punctuation))

    return characters, required_characters


def generate_password(length, use_lowercase, use_uppercase, use_digits, use_special):
    if length <= 0:
        raise ValueError("Password length must be greater than 0.")

    characters, required_characters = build_character_pool(
        use_lowercase,
        use_uppercase,
        use_digits,
        use_special
    )

    if not characters:
        raise ValueError("At least one character type must be selected.")

    if length < len(required_characters):
        raise ValueError("Password length is too short for the selected character types.")

    password_characters = required_characters[:]

    while len(password_characters) < length:
        password_characters.append(random.choice(characters))

    random.shuffle(password_characters)

    return "".join(password_characters)