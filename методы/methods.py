class Hero:
    counter = 0

    def __init__(self, name, hp):
        Hero.is_valid_name()
        self.name = name
        self.hp = hp
        Hero.counter += 1

    def take_damage(self, amount):
        self.hp -= amount

    @classmethod
    def total_created(cls):
        return cls.counter

    @staticmethod
    def is_valid_name(name):
        return len(name) > 0


h1 = Hero('Артур', 120)
h2 = Hero('Мерлин', 80)

print(Hero.total_created())
print(h1.total_created())
print(Hero.is_valid_name('Ли'))