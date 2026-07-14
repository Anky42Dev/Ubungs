def passed_password(password):
    return len(password) >= 8

assert passed_password("12345678")
assert passed_password("qwerty12")
assert not passed_password("12345")