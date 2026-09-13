students = [
  {"Name": "Hermoine", "house": "Griffindor", "patronus": "Otter"},
  {"Name": "Harry", "house": "Griffindor", "patronus": "Stag"},
  {"Name": "Draco", "house": "Slytherin", "patronus": None},
  {"Name": "Ron", "house": "Griffindor", "patronus": "Jack Russel terrier"},
]

for student in students: 
  print(student["Name"], student["house"], student["patronus"], sep=" ,")