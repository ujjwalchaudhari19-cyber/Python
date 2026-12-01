import random


def main():
  level = get_level()
  attempts = 0
  solved = False
  score = 0

  for _ in range(10):
    solved = False
    attempts = 0
    x = generate_integer(level) 
    y = generate_integer(level) 
    while attempts < 3:
        try:
            reply = int(input(f"{x} + {y} = "))
            if reply == x + y:
                solved = True
                score += 1
                break
            else:
                print("EEE")
        except ValueError:
            print("EEE")              
        attempts += 1

    if not solved:
      print(f"{x} + {y} = {x+y}")

  print(f"Score: {score}")
  

def get_level():
  while True:
    try:
      level = int(input("Level: "))
      if level in (1, 2, 3):
        return level
      else:
         continue
    except ValueError:
      continue

def generate_integer(level):
  if (level == 1):
    integer = random.randint(0,9)
  elif (level == 2):
    integer = random.randint(10,99)
  else:
    integer = random.randint(100,999)

  return(integer)
    

if __name__ == "__main__":
  main()