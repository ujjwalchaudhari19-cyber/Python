def einstein(mass):
  lightSpeed = 3*(10**8)
  mass = int(mass)
  energy = mass*(lightSpeed**2)
  return energy

def main():
  mass = input("Enter mass in kilograms: ")
  print(einstein(mass))

main()