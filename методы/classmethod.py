class Hero:
    def __init__(self, name):
        self.name = name

    @classmethod
    def describe_class(cls):
        return f'Это класс {cls.__name__}, он создаёт объекты-героев'


print(Hero.describe_class())