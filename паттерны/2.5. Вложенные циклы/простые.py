# for i in range(1,10):
#     for j in range(1,10):
#         print(f'{i} x {j} = {i * j}')
#     print()
# Таблица умножения.

# Все пары элементов списка.
# nums = [1, 2, 3, 4, 5]
# for i in range(len(nums)):
#     for j in range(i + 1, len(nums)):
#         print(nums[i], nums[j])


# Есть ли два элемента с суммой = X (наивно).
# nums = [1, 2, 3, 4, 5]
# summ = 8
# for i in range(len(nums)):
#     for j in range(i + 1, len(nums)):
#         if nums[i] + nums[j] == summ:
#             print(nums[i], nums[j])

# # Найти дубликаты сравнением каждого с каждым.
# nums = [1, 2, 3, 4, 4, 5]
# for i in range(len(nums)):
#     for j in range(i + 1, len(nums)):
#         if nums[i] == nums[j]:
#             print(nums[i], nums[j])


# Вывести прямоугольник из звёздочек N×M.
# for i in range(5):
#     for j in range(4):
#         print('*', end='')
#     print()