import secrets
import string

def generate_password(length, use_letters, use_numbers, use_symbols):
    characters = ''
    if use_letters:
        characters += string.ascii_letters
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if not characters:
        print("❌ No character types selected!")
        return None

    return ''.join(secrets.choice(characters) for _ in range(length))

def yes_no_input(prompt):
    while True:
        answer = input(prompt + " (y/n): ").strip().lower()
        if answer in ['y', 'n']:
            return answer == 'y'
        else:
            print("Please type 'y' or 'n'.")

def check_password_strength(password):
    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    score = sum([has_upper, has_lower, has_digit, has_symbol])

    if length >= 12 and score == 4:
        return "🟢 Strong"
    elif length >= 8 and score >= 3:
        return "🟡 Medium"
    else:
        return "🔴 Weak"

def main():
    print("🔐 Password Generator + Strength Checker")

    while True:
        try:
            length = int(input("Enter password length: "))
            if length <= 0:
                raise ValueError
            break
        except ValueError:
            print("❌ Please enter a positive integer.")

    use_letters = yes_no_input("Include letters?")
    use_numbers = yes_no_input("Include numbers?")
    use_symbols = yes_no_input("Include symbols?")

    password = generate_password(length, use_letters, use_numbers, use_symbols)

    if password:
        strength = check_password_strength(password)
        print(f"\n✅ Your password: {password}")
        print(f"🔎 Strength: {strength}")

if __name__ == "__main__":
    main()