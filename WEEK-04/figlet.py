import pyfiglet

def main():
  text_user = input("Input: ")
  result = pyfiglet.figlet_format(text_user)
  print(result)

if __name__ == "__main__":
    main()