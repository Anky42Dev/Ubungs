def has_duplicate(items):
    """Вернуть True, если хотя бы один элемент встречается больше одного раза."""
    for i in range(len(items)):
        for j in range((i + 1), (len(items))):
            if items[i] == items[j]:
                print(f'{items[i]}, "{items[j]}"')
                return True
    return False

print(has_duplicate([1, 2, 3, 4]))        # должно быть False
print(has_duplicate([1, 2, 3, 2]))        # должно быть True