def rotate_right(t):
    return (t[-1],) + t[:-1]

print(rotate_right((10, 20, 30, 40)))