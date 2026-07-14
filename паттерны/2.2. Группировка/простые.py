# words = ["кот", "пёс", "слон", "як", "тигр"]
# groups = {}
# for word in words:
#     key = len(word)
#     if key not in groups:
#         groups[key] = []
#     groups[key].append(word)
# print(groups)

# # Числа на чётные/нечётные (два ключа).
# numbers = [1,2,4,5,6,7]
# groups = {}
# for number in numbers:
#     key1 = 'четные'
#     key2 = 'нечетные'
#     if number % 2 == 0:
#         if key1 not in groups:
#             groups[key1] = []
#         groups[key1].append(number)
#     if number % 2 != 0:
#         if key2 not in groups:
#             groups[key2] = []
#         groups[key2].append(number)
# print(groups)

# Слова по первой букве.
# words = ['кошка','сифилис', 'коток']
# groups = {}
# for word in words:
#     key = word[0]
#     if key not in groups:
#         groups[key] = []
#     groups[key].append(word)
# print(groups)


# Имена по первой букве (телефонная книга).
# names = ['Айпери', 'Нурсултан', 'Антон']
# groups = {}
# for name in names:
#     key = name[0]
#     if key not in groups:
#         groups[key] = []
#     groups[key].append(name)
# print(groups)


# Оценки студентов по диапазонам (2-3, 4, 5).
# students = {'Айпери': 5, 'Айнур': 2, 'Бека': 4}
# groups = {}
# for student in students:
#     key1 = 5
#     key2 = 4
#     key3 = '2-3'
#     if students[student] == key1:
#         if key1 not in groups:
#             groups[key1] = []
#         groups[key1].append(student)
#     if students[student] == key2:
#         if key2 not in groups:
#             groups[key2] = []
#         groups[key2].append(student)
#     if students[student] <= 3 and students[student] >= 2:
#         if key3 not in groups:
#             groups[key3] = []
#         groups[key3].append(student)
# print(groups)
