def has_any_duplicate(items):
    for item in items:
        if items.count(item) > 1:
            return True
    return False

print(has_any_duplicate([1,2,3,4,4]))