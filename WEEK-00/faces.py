def convert(sentence):
  if ":)" in sentence:
    sentence = sentence.replace(":)", "🙂")

  if ":(" in sentence:
    sentence = sentence.replace(":(", "🙁")
  return sentence

def main():
  sentence = input("Enter message: ")

  print(convert(sentence))

main()