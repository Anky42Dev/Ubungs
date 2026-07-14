try:
    with open("todo.txt", "r") as f:
        todos = f.read()
    print(todos)
except FileNotFoundError:
    print("Списка задач пока нет. Создайте его!")