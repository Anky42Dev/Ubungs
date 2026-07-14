name = input("Введите название товара: ")
price = float(input("Введите цену: "))
qua = int(input("Введите количество: "))
print(f"{qua} * {name} = {float(qua)*price:.2f}")