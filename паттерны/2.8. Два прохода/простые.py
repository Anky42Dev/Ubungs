# Числа выше среднего.
# numbers = [ 1,234,45,6,6,7,87]
# sredne = sum(numbers) // len(numbers)
# for num in numbers:
#     if num > sredne:
#         print(num)


# На сколько каждое отличается от максимума.
# numbers = [ 1,234,45,6,6,7,87]
# max_num = max(numbers)
# for num in numbers:
#     rast = max_num - num
#     print(f"{num} отличается от {max_num} на {rast}.")

# Проценты от общей суммы.
# numbers = [ 1,234,45,6,6,7,87]
# summ = sum(numbers)
# for num in numbers:
#     percent = num/summ * 100
#     print(f"{num} = {percent:.2f}% от {summ}")


# Сколько чисел равны максимуму.
# numbers = [ 1,234,45,6,6,7,87,234]
# max_number = max(numbers)
# count = 0
# for number in numbers:
#     if number == max_number:
#         count += 1
# print(count)


# Нормализовать список (каждое / на сумму).
# numbers = [3, 7, 2, 8, 5]
# numbers1 = []
# summ = sum(numbers)
# for num in numbers:
#     num= num/summ
#     numbers1.append(num)
# print(numbers)