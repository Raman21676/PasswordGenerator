import string
import secrets


def generate_password():
    print("--- Python Password Generator ---")

    # Get password length from user
    try:
        length = int(input("Enter the desired password length: "))
        if length < 4:
            print("Password should be at least 4 characters for basic security.")
            return
    except ValueError:
        print("Please enter a valid number for the length.")
        return

    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    print("\nInclude the following in your password?")
    use_upper = input("Uppercase letters? (y/n): ").lower() == 'y'
    use_digits = input("Numbers? (y/n): ").lower() == 'y'
    use_symbols = input("Special characters/symbols? (y/n): ").lower() == 'y'

    all_chars = lower
    if use_upper:
        all_chars += upper
    if use_digits:
        all_chars += digits
    if use_symbols:
        all_chars += symbols

    # 5. Generate the password
    password = "".join(secrets.choice(all_chars) for _ in range(length))

    print(f"\n--- Your Generated Password ---")
    print(f"{password}")
    print("------------------------------")


if __name__ == "__main__":
    generate_password()