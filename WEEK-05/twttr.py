def main():
  Input = input("Input: ")
  print(f"Output: {shorten(Input)}")

def shorten(Input):
  Output = ""
  vowels={"a", "e", "i", "o", "u", "A", "E", "I", "O", "U"}
  for i in range(len(Input)):
   char = Input[i]
   if char in vowels:
     pass
   else:
    Output += char
  return(Output)

if __name__ == "__main__":
  main()