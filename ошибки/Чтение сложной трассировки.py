def first():
    return second()

def second():
    return third()

def third():
    return int("не число")

print(first())