class Hero:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f'Привет, я {self.name}'


h1 = Hero('Артур')
print(h1.greet()) 