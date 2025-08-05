# email_slicer.py

def email_slicer(email):
    """
    Splits an email address into username and domain parts.

    Args:
        email (str): The email address to slice.

    Returns:
        tuple: (username, domain) if valid email, else (None, None)
    """
    try:
        user = email[:email.index("@")]
        domain = email[email.index("@") + 1 :]
        return user, domain
    except ValueError:
        return None, None


def main():
    email = input("What is your email address?: ").strip()
    user, domain = email_slicer(email)

    if user and domain:
        print(f"Your username is '{user}' and your domain name is '{domain}'.")
    else:
        print("Invalid email address. Please enter a valid email.")


if __name__ == "__main__":
    main()
