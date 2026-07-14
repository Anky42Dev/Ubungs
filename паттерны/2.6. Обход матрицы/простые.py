# matrix = [[1, 2, 3],
#           [4, 5, 6],
#           [7, 8, 9]]
# summ = 0
# for row in matrix:
#     for value in row:
#         summ += value
# print(summ)
# Сумма всех элементов матрицы.


# Сумма главной диагонали (i == j).
# matrix = [[1, 2, 3],
#           [4, 5, 6],
#           [7, 8, 9]]
# total = 0
# for i in range(len(matrix)):
#     for j in range(len(matrix[0])):
#         if i == j:
#             total += matrix[i][j]
# print(total)

# Максимум в каждой строке.
# matrix = [[1, 2, 3],
#           [4, 5, 6],
#           [7, 8, 9]]
# max_num = matrix[0][0]
# for row in matrix:
#     for value in row:
#         if value > max_num:
#             max_num = value
# print(max_num)

# Транспонировать (поменять строки и столбцы).
# matrix = [[1, 2, 3],
#           [4, 5, 6],
#           [7, 8, 9]]
# for i in range(len(matrix)):
#     for j in range(i + 1, len(matrix)):
#         matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
# print(matrix)


# Найти позицию заданного числа в матрице.
# matrix = [[1, 2, 3],
#           [4, 5, 6],
#           [7, 8, 9]]
# target = 8
# position = None
# for i in range(len(matrix)):
#     for j in range(len(matrix[0])):
#         if matrix[i][j] == target:
#             position = (i, j)
# print(position)