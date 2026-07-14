# # Сумма чётных чисел списка. (фильтр + аккумулятор)
# numbers = [4,6,3,2,6,7]
# total = 0
# for n in numbers:
#     if n % 2 == 0:
#         total += n
# print(total)
from множества.множества import words

# Самое длинное слово, начинающееся на «а». (фильтр + максимум)
# words = ['ам', 'амбициозный','амбал']
# maximum = len(words[0])
# for word in words:
#     if word[0] == 'а' and len(word) > maximum:
#         maximum = len(word)
# print(maximum)


# Сколько слов длиннее среднего. (среднее, потом счётчик — два прохода)
# words = ['ам', 'амбициозный','амбал']
# total = 0
# count = 0
# for word in words:
#     total += len(word)
# srende = total//len(words)
# for word in words:
#     if len(word) > srende:
#         count += 1
# print(count)

# Есть ли в списке число больше 100. (флаг)
# numbers = [49, 45, 54,5]
# found = False
# for number in numbers:
#     if number >100:
#         found = True
#         break
# print(found)


# Новый список: каждое чётное в квадрат, нечётные пропустить. (фильтр + map)
# numbers = [5,455,6,4,3, 34]
# result = []
# for number in numbers:
#     if number % 2 == 0:
#         result.append(number**2)
# print(result)