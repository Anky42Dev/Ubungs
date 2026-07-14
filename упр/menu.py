items = ["чалап", "окрошка", "еч"]

def show_menu(items):
    print("Меню:")
    for item in items:
        print(f"- {item}")

def get_choice(items):
    choice = input("Введите что заказать: ")
    return choice

show_menu(items)
choice = get_choice(items)
print(f"Вы выбрали: {choice}")