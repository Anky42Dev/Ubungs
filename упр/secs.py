hours = int(input("Введите часы: "))
minutes = int(input("Введите минуты: "))
seconds = int(input("Введите секунды: "))

seconds_total = hours * 3600 + minutes * 60 + seconds
print(seconds_total)