# tags = set ()
# tags.add('выйти')
# tags.add('вoйти')
# print(tags)

words = ["яблоко", "банан", "яблоко", "вишня", "банан", "дыня"]
word = set()
for name in words:
    word.add(name)
kol = len(word)
print(f"{word} : {kol}")