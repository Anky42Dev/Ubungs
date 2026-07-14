class Hero:
    def __init__(self, name,  hp, max_hp):
        Hero.validate_hp(hp)
        self.name = name
        self.hp = hp
        self.max_hp = max_hp
    # @classmethod
    # def from_string(cls, data):
    #     name, hp = data.split(':')
    #     return cls(name, int(hp))
    #
    # @classmethod
    # def from_dict(cls, data):
    #     return cls(data['name'], data['hp'])

    @staticmethod
    def validate_hp(hp):
        if not isinstance(hp, int) or hp < 0:
            raise ValueError('HP должен быть неотрицательным целым числом')

    @staticmethod
    def hp_percent(hp, max_hp):
        return (hp / max_hp * 100)


h2 = Hero('Саша', 80, 120)
print(Hero.hp_percent(h2.hp, h2.max_hp))


