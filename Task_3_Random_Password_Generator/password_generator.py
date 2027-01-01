
import string
import secrets

def generate_password():
    print("\n===== RANDOM PASSWORD GENERATOR =====")

    try:
        length = int(input("Enter password length (8-128): "))

        if length < 8 or length > 128:
            print("Error: Length must be between 8 and 128.")
            return

        uppercase = input("Include uppercase letters? (y/n): ").lower()
        lowercase = input("Include lowercase letters? (y/n): ").lower()
        numbers = input("Include numbers? (y/n): ").lower()
        symbols = input("Include special characters? (y/n): ").lower()

        choices = [uppercase, lowercase, numbers, symbols]

        if any(choice not in ("y", "n") for choice in choices):
            print("Error: Enter only y or n.")
            return

        characters = ""
        password = []

        if uppercase == "y":
            characters += string.ascii_uppercase
            password.append(secrets.choice(string.ascii_uppercase))

        if lowercase == "y":
            characters += string.ascii_lowercase
            password.append(secrets.choice(string.ascii_lowercase))

        if numbers == "y":
            characters += string.digits
            password.append(secrets.choice(string.digits))

        if symbols == "y":
            characters += string.punctuation
            password.append(secrets.choice(string.punctuation))

        if not characters:
            print("Error: Select at least one character type.")
            return

        if len(password) > length:
            print("Error: Password length is too small.")
            return

        for _ in range(length - len(password)):
            password.append(secrets.choice(characters))

        secrets.SystemRandom().shuffle(password)

        result = "".join(password)

        print("\n===== GENERATED PASSWORD =====")
        print("Password:", result)
        print("Length:", len(result))

        selected = sum(choice == "y" for choice in choices)

        if length >= 16 and selected == 4:
            print("Strength: Very Strong")
        elif length >= 12 and selected >= 3:
            print("Strength: Strong")
        else:
            print("Strength: Moderate")

    except ValueError:
        print("Error: Please enter a valid number.")


if __name__ == "__main__":
    generate_password()
