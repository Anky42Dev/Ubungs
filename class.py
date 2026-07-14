class Character:
    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.attack = attack
    def attack_enemy(self):
        print(f"{self.name} атакует врага")

    def take_damage(self, damage):
        self.hp -= damage
        print(f'{self.name} получил {damage} урона')
class Warrior(Character):
    def __init__(self, name, hp, attack, armor):
        super().__init__(name, hp, attack)
        self.armor = armor
    def attack_enemy(self):
        print(f"{self.name} рубит мечом")
    def take_damage(self, damage):
        reduced = damage //2
        super().take_damage(reduced)
        print(f'Часть урона полглотила броня и игрок получил {reduced} урона')
    def shield(self):
        print(f"{self.name} поднял щит")
class Mage(Character):
    def attack_enemy(self):
        print(f'{self.name} выпускает огненный шар')



warrior1 = Warrior('Артур', 100, 25, 50)

character = Character('Саша', 70, 5)

mage1 = Mage('Селена', 100, 30,)
warrior1.attack_enemy()
mage1.attack_enemy()
warrior1.take_damage(10)
character.attack_enemy()