import secrets
import string

def generate_password(length: int = 16) -> str:
    if length < 8:
        raise ValueError("Password length should be at least 8 characters.")

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation
    all_chars = lowercase + uppercase + digits + symbols

    # Guarantee at least one character from each category
    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(symbols),
    ]

    # Fill the remaining length with random characters from the full 94-character set
    password += [secrets.choice(all_chars) for _ in range(length - 4)]

    # Shuffle securely so the guaranteed characters aren't always at the start
    secrets.SystemRandom().shuffle(password)

    return "".join(password)

if __name__ == "__main__":
    try:
        user_input = input("Enter password length (default 16): ").strip()
        length = int(user_input) if user_input else 16
        print(f"Generated password: {generate_password(length)}")
    except ValueError as e:
        print(f"Error: {e}")
