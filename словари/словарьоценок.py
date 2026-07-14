scores = {"Саша": 88, "Маша": 95, "Коля": 72, "Оля": 81}
for name in scores.keys():
    print(f"{name}: {scores[name]} ")
for score in scores.values():
    print(f"Все оценки: {score} ")
print(f"Средняя: {(sum(scores.values())) / len(scores)}")
best_name = None
best_score = -1
for name, score in scores.items():
    if score > best_score:
        best_score = score
        best_name = name
print(f"Лучший ученик по баллам: {best_name}: {best_score} ")
