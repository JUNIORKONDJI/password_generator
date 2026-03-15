from password_generator import PasswordGenerator

def main():

    print("=== Password Generator ===")

    length = int(input("Enter password length: "))

    generator = PasswordGenerator(length)

    password = generator.generate_password()

    print("Generated password:", password)


if __name__ == "__main__":
    main()