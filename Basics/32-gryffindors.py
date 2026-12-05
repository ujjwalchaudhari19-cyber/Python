students = [
  {"name": "Hermoine", "house": "Gryffindor"},
  {"name": "Harry", "house": "Gryffindor"},
  {"name": "Ron", "house": "Gryffindor"},
  {"name": "Draco", "house": "Slytherin"}
]

gryffindors1 = [
   student["name"] for student in students if student["house"] == "Gryffindor"
]

def is_gryffindor(s):
  return s["house"] == "Gryffindor"

for gryffindor in sorted(gryffindors1):
  print(gryffindor)

print("-----------------------------------------------------------------------")

gryffindors2 = filter(is_gryffindor, students)
for gryffindor in sorted(gryffindors2, key=lambda s: s["name"]):
  print(gryffindor["name"])