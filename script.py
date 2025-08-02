import re

def check_password_strength(password):
    length_error = len(password) < 8
    num_error = not re.search(r"\d", password)
    uppercase_error = not re.search(r"[A-Z]", password)
    lowercase_error = not re.search(r"[a-z]", password)
    symbol_error = not re.search(r"[!@#$%^&*()_+=\-{}[\]:;\"'<>,.?/]", password)
    same_symbols = bool(re.search(r"(.)\1\1", password))

    errors = {
        "less than 8 symbols": length_error,
        "No numbers": num_error,
        "No uppercase letters": uppercase_error,
        "No lowercase letters": lowercase_error,
        "No special symbols": symbol_error,
        "3 identical symbols in a row": same_symbols,
    }

    if any(errors.values()):
        print("❌ Your password is weak. Reasons:")
        for err, bad in errors.items():
            if bad:
                print(f"- {err}")
    else:
        print("✅ Your password is strong!")

user_password = input("Enter your password: ")
check_password_strength(user_password)
