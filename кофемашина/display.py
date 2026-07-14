def show_menu(recipes):
    """Вывести напитки с ценами."""
    print("Сегодняшнее меню:")
    for drink, info in recipes.items():
        print(f"  - {drink}: {info['цена']:.2f} руб.")

def show_report(resources):
    """Вывести текущий уровень ресурсов."""
    print("Ресурсы:")
    for item, amount in resources.items():
        print(f"  {item}: {amount}")

def show_admin_commands(commands):
    """Вывести доступные команды администратора."""
    print(f"Команды: {', '.join(sorted(commands))}")