# words = ["кот", "пёс", "кот", "кот", "пёс"]
# counts = {}
# for word in words:
#     if word not in counts:
#         counts[word] = 1
#     else:
#         counts[word] += 1
# print(counts)
#
# Частота каждой буквы в строке.
# stroka = 'автомат'
# counts = {}
# for char in stroka:
#     if char not in counts:
#         counts[char] = 1
#     else:
#         counts[char] += 1
# print(counts)


# # Самый частый элемент (счётчик + максимум по значениям).
# words = ["кот", "пёс", "кот", "кот", "пёс"]
# counts = {}
# for word in words:
#     if word not in counts:
#         counts[word] = 1
#     else:
#         counts[word] += 1
# maximum_count = 0
# most_common = ""
#
# for word in counts:
#     if counts[word] > maximum_count:
#         maximum_count = counts[word]
#         most_common = word
#
# print(most_common)
# print(maximum_count)


# Есть ли элемент, встречающийся более 2 раз.
# words = ["кот", "пёсh", "котh", "коhт", "пhёс"]
# found = False
# count = {}
# for word in words:
#     if word in count:
#         count[word] += 1
#     else:
#         count[word] = 1
# for word in words:
#     if count[word] > 2:
#         found = True
# print(found)


# Первый неповторяющийся символ.
stroka = 'автомат'
counts = {}
position = 0
for char in stroka:
    if char not in counts:
        counts[char] = 1
    else:
        counts[char] += 1
for i in range(len(stroka)):
    if counts[stroka[i]] == 1:
        position = i
        break
print(f"Первый неповторящийся элемент на позиции: {position}")

