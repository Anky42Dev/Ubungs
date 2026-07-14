class Hero:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
    def __str__(self):
        return self.name
    def __eq__(self, other):
        return self.name == other.name and self.hp == other.hp
    def __lt__(self, other):
        return self.hp < other.hp
    def __bool__(self):
        return self.hp > 0
    def __len__(self):
        return self.name
    def __add__(self, other):
        new_name = f'{self.name} {other.name}'
        new_hp = self.hp + other.hp
        return Hero(new_name, new_hp)

h1 = Hero("Артур", 0)
h2 = Hero("Артур2", 100)
h3 = Hero('Елена', 80)

team = h2 + h3
print(team)