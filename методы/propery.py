# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#
#     @property
#     def area(self,):
#         return self.width * self.height
#
# r = Rectangle(4, 5)
# print(r.area)
# r.width = 10
# print(r.area)


class User:
    def __init__(self, first_name, last_name, bearth_year):
        self.first_name = first_name
        self.last_name = last_name
        self.bearth_year = bearth_year

    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'

    @property
    def age(self):
        return 2026 - self.bearth_year

u1 = User('Артур', 'Петров', 2007)
print(u1.full_name)
print(u1.first_name)
print(u1.age)