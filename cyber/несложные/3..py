counts = {}
op = input("Введите строку: ")
for symbol in op:
    if symbol in counts:
        counts[symbol] += 1
    else:
        counts[symbol] = 1
print(counts)