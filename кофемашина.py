COIN_VALUES = (
    ("рубль", 1.00),
    ("пятьдесят копеек", 0.50),
    ("десять копеек", 0.10),
    ("пять копеек", 0.05),
)

ADMIN_COMMANDS = {"отчёт", "пополнить", "выкл"}

recipes = {
    "эспрессо": {
        "цена": 3.00,
        "вода": 50,
        "молоко": 0,
        "зёрна": 18,
    },
    "латте": {
        "цена": 4.50,
        "вода": 200,
        "молоко": 150,
        "зёрна": 24,
    },
    "капучино": {
        "цена": 4.00,
        "вода": 250,
        "молоко": 100,
        "зёрна": 24,
    },
}

resources = {
    "вода": 1000,
    "молоко": 500,
    "зёрна": 200,
}


def show_menu(recipes):
    """Вывести напитки с ценами."""
    print("Сегодняшнее меню:")
    for drink, info in recipes.items():
        print(f"  - {drink}: {info['цена']:.2f} руб.")

def has_enough_resources(recipe, resources):
    """Вернуть True, если всех ингредиентов рецепта хватает."""
    for ingredient, amount in recipe.items():
        if ingredient == "цена":
            continue
        if resources.get(ingredient, 0) < amount:
            return False
    return True

def consume_resources(recipe, resources):
    """Вычесть количество ингредиентов рецепта из ресурсов."""
    for ingredient, amount in recipe.items():
        if ingredient == "цена":
            continue
        resources[ingredient] = resources[ingredient] - amount

def show_report(resources):
    """Вывести текущий уровень ресурсов."""
    print("Ресурсы:")
    for item, amount in resources.items():
        print(f"  {item}: {amount}")


print("Добро пожаловать в Кофемашину!")

while True:
    show_menu(recipes)
    print(f"Команды администратора: {', '.join(sorted(ADMIN_COMMANDS))}")
    choice = input("Что желаете? ").lower()

    if choice == "выкл":
        break
    if choice == "отчёт":
        show_report(resources)
        continue
    if choice == "пополнить":
        resources["вода"] = 1000
        resources["молоко"] = 500
        resources["зёрна"] = 200
        print("Ресурсы пополнены.")
        continue

    if choice not in recipes:
        print(f"Извините, у нас нет '{choice}'.")
        continue

    recipe = recipes[choice]
    if not has_enough_resources(recipe, resources):
        print(f"Извините, недостаточно ингредиентов для {choice}.")
        continue

    consume_resources(recipe, resources)
    print(f"Один {choice} уже готовится! С вас {recipe['цена']:.2f} руб.")

print("До свидания!")