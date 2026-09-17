def main():
  fruit = input("Fruit: ").title()
  print(check_item(fruit))

def check_item(item):
  if item == "Apple":
    calories = 130
    return calories
  elif item == "Avacado" or item == "Banana":
    calories = 110
    return calories
  elif item == "Pear" or item == "Sweet Cherries":
    calories = 100
    return calories
  elif item == "Grapes" or item == "Kiwifruit":
    calories = 90
    return calories
  elif item == "Orange" or item == "Watermelon":
    calories = 80
    return calories
  elif item == "Plum":
    calories = 70
    return calories
  elif item == "Grapefruit" or item == "Nectarine" or item == "Peach":
    calories = 60
    return calories
  elif item == "Avocado" or item == "Cantaloue" or item == "Honeydew Melon" or item == "Pineapple" or item == "Strawberry" or item == "Tangerine":
    calories = 50
    return calories
  elif item == "Lime":
    calories = 20
    return calories
  elif item == "Lemon":
    calories = 15
    return calories
  else:
    return "No Data Found"

main()