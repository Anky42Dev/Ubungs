def second_largest(numbers):
    largest = numbers[0]
    second = numbers[1]
    for n in numbers:
        if n > largest:
            second = largest
            largest = n
    return second
print(second_largest([1, 2, 3, 4, 5]))
print(second_largest([5, 3, 1, 4, 2]))