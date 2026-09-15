def main():
  print("Enter space between operator and operand")
  expression = input("Expression: ").split()
  x = float(expression[0])
  y = expression[1]
  z = float(expression[2])
  print(check_expression(x, y, z))
  

def check_expression(x, y, z):
  if(y == "+"):
    return (x+z)
  elif(y == "-"):
    return x-z
  elif(y=="*"):
    return x*z
  elif(y=="/"):
    if(z!=0):
      return x/z
    else:
      return "Invalid denominator"
  else:
    return "Enter valid expression"

  

main()