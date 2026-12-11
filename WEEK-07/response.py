import re


def main():
    email = input("What's your email address? ").strip()
    if is_valid(email):
        print("Valid")
    else:
        print("Invalid")


def is_valid(email):
    pattern = r"^[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)+$"
    return bool(re.search(pattern, email))


if __name__ == "__main__":
    main()