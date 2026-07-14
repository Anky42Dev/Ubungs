# names = ["Аня", "Боря", "Вера"]
# scores = [90, 75, 88]
# for name, score in zip(names, scores):
#     print(name, score)
#
# Сумма произведений (цена × количество).
# prices = [100, 34,56]
# quantity = [5,6,7]
# for price, quantity in zip(prices, quantity):
#     print(f'{price * quantity}')

# Кто набрал больше порога.
# names = ["Аня", "Боря", "Вера"]
# scores = [90, 75, 88]
# for name, score in zip(names, scores):
#     if score > 60:
#         print(f'Прошли по оценкам: {name} - {score}')
#

# Составить словарь из двух списков (dict(zip(a, b))).
# list1 = [1,2,3,4,5]
# list2 = ['opa', 'yo', 'biatch', 'meme', 'mip']
# result = dict(zip(list1, list2))
# print(result)

# Посчитать, в скольких позициях два списка совпадают.
list1 = [1,76,65,67,69]
list2 = [1,7,65,67,69]

count = 0
for l1, l2 in zip(list1, list2):
    if l1 == l2:
        count += 1
print(count)