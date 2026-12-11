from datetime import datetime
import sys
from num2words import num2words

def main():
  date = input("Enter Birthdate: ")
  minute = minutes(date)
  print(convert(minute))

def minutes(date):
  try:
    date_string =  f"{date} 00:00:00"
    start_date = datetime.strptime(date_string, "%Y-%m-%d %H:%M:%S")
    now = datetime.now()

    minutes = (now - start_date).total_seconds() / 60
    return (int(minutes))

  except ValueError:
    sys.exit("Invalid date")

def convert(minute):
  word = num2words(minute)
  word = word.replace(" and ", "-").replace(", ", " ")
  return word

if __name__ == "__main__":
  main()
