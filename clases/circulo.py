from main import Cilindro
import math

class Circulo(Cilindro):
    def __init__(self, x, y, radio):
        self.x = x
        self.y = y
        self.radio = abs(radio)

    def calcular_area(self):
        return math.pi * self.radio ** 2

    def calcular_perimetro(self):
        return 2 * math.pi * self.radio
