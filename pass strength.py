import random
import string


def generate_password(length, use_upper, use_lower, use_digits, use_special):
    """Build a password from the selected character pools."""
    pools = []
    if use_upper:
        pools.append(string.ascii_uppercase)
    if use_lower:
        pools.append(string.ascii_lowercase)
    if use_digits:
        pools.append(string.digits)
    if use_special:
        pools.append("!@#$%^&*()= |?~".replace(" ", ""))

    if not pools:
        return None  # nothing selected

    # Guarantee at least one char from each selected pool
    password_chars = [random.choice(pool) for pool in pools]

    # Fill the rest from the combined pool
    combined = "".join(pools)
    while len(password_chars) < length:
        password_chars.append(random.choice(combined))

    random.shuffle(password_chars)
    return "".join(password_chars[:length])


def ask_yes_no(prompt):
    while True:
        answer = input(prompt + " (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter 'y' or 'n'.")


def main():
    print("=== Password Generator ===\n")

    while True:
        # Get length
        while True:
            try:
                length = int(input("Enter password length (min 4): "))
                if length < 4:
                    print("Length must be at least 4.")
                    continue
                break
            except ValueError:
                print("Please enter a valid number.")

        # Get character options
        use_upper = ask_yes_no("Include uppercase letters?")
        use_lower = ask_yes_no("Include lowercase letters?")
        use_digits = ask_yes_no("Include digits?")
        use_special = ask_yes_no("Include special characters?")

        password = generate_password(
            length, use_upper, use_lower, use_digits, use_special
        )

        if password is None:
            print("\nYou must select at least one character type.\n")
            continue

        print(f"\nYour generated password: {password}\n")

        if not ask_yes_no("Generate another?"):
            print("Goodbye!")
            break
        print()


if __name__ == "__main__":
    main()
