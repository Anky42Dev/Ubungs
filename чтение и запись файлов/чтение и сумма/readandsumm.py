with open("numders.txt", "r") as f:
    summ = 0
    for line in f:
        line1 = int(line.strip())
        summ += line1
print(summ)
