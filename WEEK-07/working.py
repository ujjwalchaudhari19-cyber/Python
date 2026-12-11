import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    pattern = r"^([1-9]|1[0-2])(?::([0-5]\d))? (AM|PM) to ([1-9]|1[0-2])(?::([0-5]\d))? (AM|PM)$"
    match = re.search(pattern, s)
    if not match:
        raise ValueError("Invalid time format")

    start_hour, start_min, start_meridiem, end_hour, end_min, end_meridiem = match.groups()

    start_24 = format_24(int(start_hour), start_min, start_meridiem)
    end_24 = format_24(int(end_hour), end_min, end_meridiem)

    return f"{start_24} to {end_24}"


def format_24(hour, minute, meridiem):
    minute = minute if minute is not None else "00"

    if meridiem == "AM":
        if hour == 12:
            hour = 0
    elif meridiem == "PM":
        if hour != 12:
            hour += 12

    return f"{hour:02}:{minute}"


if __name__ == "__main__":
    main()