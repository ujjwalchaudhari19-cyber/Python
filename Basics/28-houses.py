students = [
  {"name": "Hermoine", "house": "Gryffindor"},
  {"name": "Harry", "house": "Gryffindor"},
  {"name": "Ron", "house": "Gryffindor"},
  {"name": "Padma", "house": "Ravenclaw"},
  {"name": "Draco", "house": "Slytherin"}
]

houses = set()
for student in students:
  houses.add(student["house"])
   
for house in sorted(houses):
  print(house)