pred = input("Введите предложение: ")
slova = pred.split()

count = 0

for i in slova:
    if len(i) >= 4:
        count += 1

print(f"Слов с 4 и более буквами: {count}")