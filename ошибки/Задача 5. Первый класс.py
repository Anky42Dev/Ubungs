class Character:
    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.attack = attack

    def hit(self, target):
        target.hp -= self.attack

warrior = Character("Артур", 100, 20)
mage = Character("Мерлин", 60, 15)
warrior.hit(mage)
assert mage.hp == 40