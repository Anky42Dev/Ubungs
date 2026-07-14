
while True:
    data = input("Введите дату в формате 'ГГГГ-ММ-ДД'")
    data1 = data.split('-')
    try:
        year = int(data1[0])
        month = int(data1[1])
        day = int(data1[2])
        print(f'{year}-{month}-{day}')
        break
    except ValueError:
        print("Попробуйте ввести еще раз: ")
        continue
    except IndexError:
        print("Введите полную дату: ")
        continue

