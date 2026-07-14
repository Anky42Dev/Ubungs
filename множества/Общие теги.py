tags = {"первый", "второй"}
tags1 = {"третий", "второй"}

print("В обоих:", tags & tags1)
print("Только в первом:", tags - tags1)
print("Только во втором:", tags1 - tags)