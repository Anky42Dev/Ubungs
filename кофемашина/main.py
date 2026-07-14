from data import RECIPES, STARTING_RESOURCES, ADMIN_COMMANDS
from machine import has_enough_resources, consume_resources, refill_resources
from display import show_menu, show_report, show_admin_commands


def main():
    print("Добро пожаловать в Кофемашину!")
    resources = dict(STARTING_RESOURCES)   # создаём изменяемую копию

    while True:
        show_menu(RECIPES)
        show_admin_commands(ADMIN_COMMANDS)
        choice = input("Что желаете? ").lower()

        if choice == "выкл":
            break
        if choice == "отчёт":
            show_report(resources)
            continue
        if choice == "пополнить":
            refill_resources(resources, STARTING_RESOURCES)
            print("Ресурсы пополнены.")
            continue

        if choice not in RECIPES:
            print(f"Извините, у нас нет '{choice}'.")
            continue

        recipe = RECIPES[choice]
        if not has_enough_resources(recipe, resources):
            print(f"Извините, недостаточно ингредиентов для {choice}.")
            continue

        consume_resources(recipe, resources)
        print(f"Один {choice} уже готовится! С вас {recipe['цена']:.2f} руб.")

    print("До свидания!")


if __name__ == "__main__":
    main()