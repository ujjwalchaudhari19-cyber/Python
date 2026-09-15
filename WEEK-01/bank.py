def main():
  greet = input("Greeting: ")
  greet = greet.lower().strip()
  print(check_first_alpha(greet))

def check_first_alpha(greet):
  if(greet[0]=='h'):
    if(greet[1:5]=="ello"):
      return "$0"
    else:
      return "$20"
  else:
    return "$100"

main()