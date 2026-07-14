minutes = int(input("Введите количество минут: "))
hours = int(minutes // 60)
minutes %= 60
print(hours, "часа", minutes, "минут")