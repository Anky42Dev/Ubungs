# fruits = ["яблоко", "банан", "вишня"]
# for i, fruit in enumerate(fruits):
#     print(f"{i + 1}. {fruit}")

# Взять элементы на чётных позициях.
# elemets = [1,2,4,6,7,8,9]
# for i, elem in enumerate(elemets):
#     if i % 2 == 0:
#         print(elem)

# Найти индексы ВСЕХ вхождений элемента.
# elemets = [1,2,4,6,7,8,8,9]
# result = {}
# for i, elem in enumerate(elemets):
#     key = elemets[i]
#     if key not in result:
#         result[key] = []
#     result[key].append(i)
# print(result)

# # Поменять местами элемент с его позицией в паре.
# words = ["кот", "пёс", "лиса"]
# for pair in enumerate(words):
#     print(f'{pair[1]}-{pair[0]}')

# Сравнить каждый элемент с предыдущим (i > 0 и list[i-1]).
elements = [1,2,4,6,7,8,8,9]
for i, elem in enumerate(elements):
    if i > 0:
        if elements[i] > elements[i-1]:
            print(f'{elements[i]} > {elements[i-1]}')
        elif elements[i] == elements[i-1]:
            print(f'{elements[i]} = {elements[i-1]}')
        else:
            print(f'{elements[i]} < {elements[i-1]}')