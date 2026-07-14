tasks = ["писать", "кодить", "тестировать", "спать"]
tasks.append("кофе")
tasks.remove("тестировать")
last = tasks.pop()
tasks.sort()
print(tasks)
print(last)