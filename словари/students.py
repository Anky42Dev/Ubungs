students = {
    "Айпери" : {"grade": 96, "age": 18},
    "Умутай" : {"grade": 94, "age": 18},
    "Лейла" : {"grade": 76, "age": 18},
}
for name, info in students.items():
    print(f"{name}:")
    for grade, age in info.items():
        print(f" {grade}: {age}")
