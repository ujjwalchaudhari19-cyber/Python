import random

def main():
  while True:
    try:
      n = int(input("Level: "))
      random_number = random.randint(1, n)
      break
    except ValueError:
      continue

  while True:
    try: 
      guess = int(input("Guess: "))
      if(guess < 0 or n <= 0):
        continue
      print(check(guess, random_number))
      break
    except ValueError:
      continue
      

def check( guess, random_number):
  if(guess == random_number):
    return "Just right!"
  elif (guess > random_number):
    return "Too large!"
  else:
    return "Too small!"

main()