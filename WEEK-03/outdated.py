months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

def main():
    while True:
        date_str = input("Date: ").strip()

        # Format 1: M/D/YYYY (e.g., 9/8/1636)
        if "/" in date_str:
            parts = date_str.split("/")
            if len(parts) == 3:
                try:
                    month = int(parts[0])
                    day = int(parts[1])
                    year = int(parts[2])

                    if 1 <= month <= 12 and 1 <= day <= 31:
                        print(f"{year:04d}-{month:02d}-{day:02d}")
                        break
                except ValueError:
                    pass

        # Format 2: Month Day, Year (e.g., September 8, 1636)
        elif "," in date_str:
            try:
                # Split at comma to separate the year from "Month Day"
                month_day, year_part = date_str.split(",")
                year = int(year_part.strip())

                # Split month and day
                month_name, day_part = month_day.strip().split()
                day = int(day_part)

                if month_name in months:
                    month = months.index(month_name) + 1
                    if 1 <= day <= 31:
                        print(f"{year:04d}-{month:02d}-{day:02d}")
                        break
            except (ValueError, IndexError):
                pass

if __name__ == "__main__":
    main()