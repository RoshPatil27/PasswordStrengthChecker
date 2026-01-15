from rules import has_uppercase, has_lowercase, has_digit, check_length

def password_strength_checker():
    password = input("Enter your password: ")

    length_ok = check_length(password)
    upper_ok = has_uppercase(password)
    lower_ok = has_lowercase(password)
    digit_ok = has_digit(password)

    print("\n--- PASSWORD ANALYSIS ---")

    if length_ok:
        print("✔ Minimum length satisfied")
    else:
        print("✖ Password must be at least 8 characters long")

    if upper_ok:
        print("✔ Contains uppercase letter")
    else:
        print("✖ Add at least one uppercase letter")

    if lower_ok:
        print("✔ Contains lowercase letter")
    else:
        print("✖ Add at least one lowercase letter")

    if digit_ok:
        print("✔ Contains digit")
    else:
        print("✖ Add at least one digit")

    score = length_ok + upper_ok + lower_ok + digit_ok

    print("\nPassword Strength:", end=" ")

    if score == 4:
        print("Strong")
    elif score == 3:
        print("Medium")
    else:
        print("Weak")


if __name__ == "__main__":
    password_strength_checker()
    print("\n Thank you for using Password Strength Checker")
    