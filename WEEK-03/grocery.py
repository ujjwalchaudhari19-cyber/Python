Items = []
while True:
  try:
    item = input("Item: ").upper()
    Items.append(item)
  except EOFError:
    print()
    print("Final list:")
    break
final_set = set(Items)

for i in final_set:
  count_items = Items.count(i)
  print(count_items, i)