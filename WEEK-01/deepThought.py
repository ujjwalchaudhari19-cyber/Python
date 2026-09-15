def main():
  answer = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ")
  answer = answer.lower()
  print(check_answer(answer))

def check_answer(ans):
  if (ans == "42" or ans=="forty-two" or ans=="forty two"):
    return "Yes"
  else: 
    return "NO"

main()