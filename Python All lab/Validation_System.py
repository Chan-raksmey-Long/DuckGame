import re


def validate_name(name):
    """Validate a user's name."""
    errors = []

    if not isinstance(name, str) or not name.strip():
        errors.append("Name cannot be empty.")
        return errors

    cleaned_name = name.strip()

    if len(cleaned_name) < 2:
        errors.append("Name must contain at least 2 characters.")

    return errors


def validate_password(password, min_length=8):
    """Check whether a password is strong enough."""
    errors = []

    if not isinstance(password, str) or not password:
        errors.append("Password cannot be empty.")
        return errors

    if len(password) < min_length:
        errors.append(f"Password must be at least {min_length} characters long.")

    if not any(char.isupper() for char in password):
        errors.append("Password must contain at least one uppercase letter.")

    if not any(char.isdigit() for char in password):
        errors.append("Password must contain at least one number.")

    special_characters = "!@#$%^&*()_+-=[]{}|;:'\",.<>?/~`"
    if not any(char in special_characters for char in password):
        errors.append("Password must contain at least one special character.")

    return errors


def validate_email(email):
    """Validate email structure and formatting."""
    errors = []

    if not isinstance(email, str) or not email:
        errors.append("Email cannot be empty.")
        return errors

    if email != email.strip():
        errors.append("Email cannot contain leading or trailing spaces.")

    if " " in email:
        errors.append("Email cannot contain spaces.")

    email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    if not re.fullmatch(email_pattern, email):
        errors.append("Email format is invalid.")

    return errors


def validate_phone(phone, valid_lengths=(10, 11)):
    """Validate that a phone number contains only digits and valid length."""
    errors = []

    if not isinstance(phone, str) or not phone:
        errors.append("Phone number cannot be empty.")
        return errors

    if not phone.isdigit():
        errors.append("Phone number must contain only numeric digits.")

    if len(phone) not in valid_lengths:
        errors.append("Phone number must be 10 or 11 digits long.")

    return errors


def validate_registration(name, email, password, phone):
    """Run all validation checks and collect every error."""
    errors = {
        "name": validate_name(name),
        "email": validate_email(email),
        "password": validate_password(password),
        "phone": validate_phone(phone),
    }

    filtered_errors = {field: messages for field, messages in errors.items() if messages}

    return {
        "success": len(filtered_errors) == 0,
        "errors": filtered_errors,
    }


def display_result(result):
    """Print registration status in a readable format."""
    if result["success"]:
        print("Registration successful. All inputs are valid.")
    else:
        print("Registration failed. Please fix the following errors:")
        for field, messages in result["errors"].items():
            for message in messages:
                print(f"- {field.title()}: {message}")


def main():
    print("User Registration Validation System")
    print("-" * 35)

    name = input("Enter your name: ")
    email = input("Enter your email: ")
    password = input("Enter your password: ")
    phone = input("Enter your phone number: ")

    result = validate_registration(name, email, password, phone)
    display_result(result)


if __name__ == "__main__":
    main()