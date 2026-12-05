def main():
  yell("This", "is", "CS50")

def yell(*words):
  uppercased1 = [word.upper() for word in words]
  uppercased2 = map(str.upper, words)
  print(*uppercased1)
  print(*uppercased2)

if __name__ == "__main__":
  main()