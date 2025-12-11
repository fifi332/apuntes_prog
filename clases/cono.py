from circulo import Circulo
import math

class cono(Circulo):
    def __init__(self, x, y, radio, altura):
        super().__init__(x, y, radio)
        self.altura = abs(altura)

    def calcular_area(self):
        generatriz = math.sqrt(self.radio ** 2 + self.altura ** 2)
        return super().calcular_area() + math.pi * self.radio * generatriz

    def calcular_volumen(self):
        return (1/3) * math.pi * self.radio ** 2 * self.altura