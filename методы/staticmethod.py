class Temperature:
    def __init__(self,celsius):
        self.celsius = celsius

    @staticmethod
    def c_to_f(celsius):
        return celsius * 1.8 + 32

    @staticmethod
    def f_to_c(fahrenheit):
        return fahrenheit * 1.8 + 32

