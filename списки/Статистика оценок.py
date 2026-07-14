scores = [72, 85, 91, 68, 77, 95, 82]
scores.sort()
for score in scores:
    largest = scores[-1]
    smallest = scores[0]
    sredne = (largest + smallest) / 2
print(f"Наивысший балл {largest}, наименьший балл {smallest}, среднй балл {sredne:.2f}")