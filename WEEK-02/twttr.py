def main():
  Input = input("Input: ")
  Output = ""

  vowels={"a", "e", "i", "o", "u", "A", "E", "I", "O", "U"}
  for i in range(len(Input)):
   char = Input[i]
   if char in vowels:
     pass
   else:
    Output += char

  print(Output)
main()