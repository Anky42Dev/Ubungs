pred = input("Введите предложение: ")
slova = pred.split(" ")
mno = set()
for slova in slova:
    mno.add(slova)
dlina = len(mno)
print(f"{mno}: {dlina}")