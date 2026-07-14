korzina = []
while True:
    tovar = input("\nВведите товар для добавления в корзину"
                  "\nЧтобы удалить товар введите 'удалить'"
                  "\nЧтобы выйти введите 'выйти': ")
    if tovar == 'удалить':
        delete_item = input("Введите товар который хотите удалить: ")
        if delete_item in korzina:
            korzina.remove(delete_item)
    elif tovar == "выйти":
        break
    else:
        korzina.append(tovar)

print("Корзина: ")
for i, item in enumerate(korzina, start=1):
    print(i, item)