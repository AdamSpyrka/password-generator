from password_generator import generate_password


def ask_yes_no(question):
    while True:
        answer = input(question).strip().lower()

        if answer == "y":
            return True
        elif answer == "n":
            return False
        else:
            print("Please enter 'y' or 'n'.")


def main():
    print("=== Password Generator ===")

    try:
        length = int(input("Enter password length: "))

        use_lowercase = ask_yes_no("Include lowercase letters? (y/n): ")
        use_uppercase = ask_yes_no("Include uppercase letters? (y/n): ")
        use_digits = ask_yes_no("Include digits? (y/n): ")
        use_special = ask_yes_no("Include special characters? (y/n): ")

        password = generate_password(
            length,
            use_lowercase,
            use_uppercase,
            use_digits,
            use_special
        )

        print(f"Generated password: {password}")

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()