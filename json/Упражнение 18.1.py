import json

try:
    with open("shopping.json", "r", encoding="utf-8") as f:
        state = json.load(f)
except FileNotFoundError:
    print("Такого файла нет. Будет создан новый.")
    state = []
except json.decoder.JSONDecodeError:
    print("Файл поврежден.")
    state = []

while True:
    tovars = input("Введите товар или 'готово' для сохранения: ")

    if tovars == "готово":
        break

    state.append(tovars)

with open("shopping.json", "w", encoding="utf-8") as f:
    json.dump(state, f, indent=2, ensure_ascii=False)