# Дан список чисел. Найти сумму только отрицательных чисел.
# numbers = [-6,56,65,-54,-2]
# total = 0
# for num in numbers:
#     if num < 0:
#         total += num
# print(total)
#
# 2. Дан список слов. Посчитать, сколько слов начинается на букву «к» (без учёта регистра).
# words = ['колокол', 'кремний', 'толв']
# count = 0
# for word in words:
#     if word[0].lower() == 'к':
#         count += 1
# print(count)

# 3. Дан список чисел. Найти самое большое число и вывести, на какой оно позиции (индексе) в списке.
# numbers = [-6,56,65,-54,-2]
# maximum = numbers[0]
# position = 0
# for i in range(1,len(numbers)):
#     if numbers[i] > maximum:
#         maximum = numbers[i]
#         position = i
# print(position)

# 4. Дана строка. Вывести только гласные буквы этой строки, каждую с новой строки.
# stroka = 'амперметр'
# vowels = ["а", "е", "ё", "и", "о", "у", "ы", "э", "ю", "я"]
# for char in stroka:
#     if char in vowels:
#         print(char)

# 5. Дан список чисел от 1 до N (например, range(1, 21)). Посчитать, сколько среди них делится и на 3, и на 5 одновременно.
# numbers = list(range(1, 21))
# count = 0
# for number in numbers:
#     if number % 3 == 0 and number % 5 == 0:
#         count += 1
# print(count)