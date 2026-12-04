def main():
  greet = input("Greeting: ")
  greet = greet.lower().strip()
  print(check_first_alpha(greet))

def check_first_alpha(greet):
  if(greet.startswith("hello")):
    return "$0"
  elif greet.startswith("h"):
    return "$20"
  else:
    return "$100"

if __name__ == "__main__":
  main()