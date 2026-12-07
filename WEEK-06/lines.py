import sys
from pathlib import Path

if len(sys.argv) < 2:
  sys.exit("Too few command-line arguments")

elif len(sys.argv) >2:
  sys.exit("Too many command-line arguments")

else:

  if sys.argv[1].endswith(".py") == False:
    sys.exit("Not a Python file")

  else:
    file_path = Path ()/sys.argv[1]

    if file_path.is_file():
      count = 0
      with open(sys.argv[1]) as file:
        for line in file:
          stripped = line.lstrip()
          if stripped and not stripped.endswith("#"):
            count += 1
      print(count)

    else:
      sys.exit("File not found")