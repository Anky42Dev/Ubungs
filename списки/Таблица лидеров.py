entries = []
while True:
    name = input("Введите имя: ")
    if name == "готово":
        break
    score = int(input("Введите балл: "))
    entries.append((name, score))
    sorted_entries = sorted(entries, key=lambda x: x[1], reverse=True)
    print("---")
    for n, s in sorted_entries:
        print(n, s)