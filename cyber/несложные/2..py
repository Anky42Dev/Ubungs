
def is_strong(password):
    has_digit = False
    has_upper = False
    has_lower = False

    for symbol in password:
        if symbol.isdigit():
            has_digit = True
        if symbol.isupper():
            has_upper = True
        if symbol.islower():
            has_lower = True
    return has_digit and has_upper and has_lower
assert is_strong("jfdnjknf776fF") == True