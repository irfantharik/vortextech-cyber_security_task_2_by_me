def check_password_strength(password: str) -> dict:
    """
    Evaluates a password and returns a dict with the rating and feedback.
    """
    feedback = []

    # Common password check - overrides everything else
    if password.lower() in COMMON_PASSWORDS:
        return {
            "rating": "Weak",
            "feedback": ["This is one of the most commonly used passwords. Choose something unique."]
        }

    length_ok = len(password) >= 8
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(not c.isalnum() for c in password)

    if not length_ok:
        feedback.append("Use at least 8 characters.")
    if not has_upper:
        feedback.append("Add an uppercase letter.")
    if not has_lower:
        feedback.append("Add a lowercase letter.")
    if not has_digit:
        feedback.append("Add a number.")
    if not has_special:
        feedback.append("Add a special character (e.g. !, @, #, $).")

    checks_passed = sum([length_ok, has_upper, has_lower, has_digit, has_special])

    if checks_passed <= 2:
        rating = "Weak"
    elif checks_passed in (3, 4):
        rating = "Medium"
    else:
        rating = "Strong"

    if not feedback:
        feedback.append("Good password. No changes needed.")

    return {"rating": rating, "feedback": feedback}


def main():
    test_passwords = [
        "123456",
        "password",
        "salman123",
        "Salman123",
        "Salman123!",
        "K9$mP2#vQx7z"
    ]

    print("Password Strength Checker\n" + "=" * 30)
    for pwd in test_passwords:
        result = check_password_strength(pwd)
        print(f"\nPassword: {pwd}")
        print(f"Rating:   {result['rating']}")
        print("Feedback:")
        for line in result["feedback"]:
            print(f"  - {line}")

    print("\n" + "=" * 30)
    user_pwd = input("\nEnter a password to check (or press Enter to skip): ").strip()
    if user_pwd:
        result = check_password_strength(user_pwd)
        print(f"\nRating: {result['rating']}")
        print("Feedback:")
        for line in result["feedback"]:
            print(f"  - {line}")


if __name__ == "__main__":
    main()
