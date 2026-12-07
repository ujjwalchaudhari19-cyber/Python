import sys
import csv
from tabulate import tabulate

if len(sys.argv) !=2 :
  if len(sys.argv) > 2:
    sys.exit("Too many command-line argument")
  else:
    sys.exit("Too few command-line argument")

else:
  if sys.argv[1].endswith(".csv") == False:
    sys.exit("Not a CSV file")

  else:
    try:
      with open(sys.argv[1]) as file:
        reader = csv.reader(file)
        data = list(reader)

      ascii_table = tabulate(data[1:], headers=data[0], tablefmt="grid")
      print(ascii_table)

    except(FileNotFoundError):
      sys.exit("File not found")