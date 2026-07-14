# def print_banner():
#     print('''Доброе пожалоать''')
# print_banner()

# def multiply(a, b):
#     return a * b
# print(multiply(2, 3))

# def area_of_rectangle(width, height):
#     return width * height
# print(area_of_rectangle(3,6))

# def full_name(first, last):
#     return f"{first} {last}"
#
# def initials(first, last):
#     return f"{first[0]}.{last[0]}."
#
# print(full_name("Айпери", "Абакирова"))
# print(initials("Айпери", "Абакирова"))
# def square(n):
#     return n * n
# print(square(5))

# def is_even(n):
#     if n % 2 == 0:
#         return True
#     else:
#         return False
# print(is_even(5))

# def bmi(weight_kg, height_m):
#     return weight_kg / (height_m ** 2)
#
# print(f"{bmi(57, 1.75):.2f}")

def average(numbers):
    total = 0

    if numbers == []:
        return 0

    for i in numbers:
        total += i

    return total / len(numbers)

print(average([1,2,3,4,5,6,7,8,9,10]))
print(average([]))
print(average([5, 10]))