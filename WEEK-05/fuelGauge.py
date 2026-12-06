def main():
    while True:
        try:  
            percentage = convert(input("Fraction: "))
            break
        except (ValueError, ZeroDivisionError):          # the two exceptions convert can raise
            pass
    print(gauge(percentage))


def convert(fraction):
    x, y = fraction.split("/")
    x, y = int(x), int(y)
    if y == 0:
        raise ZeroDivisionError("Can't divide anything by zero")
    if x > y:
      raise ValueError("Numerator can't be greater than denominator")
    return round((x/y)*100)                    # percentage as a rounded int


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage > 99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()