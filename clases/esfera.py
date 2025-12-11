from circulo import Circulo

class Esfera(Circulo):
    def __init__(self, x, y, radio):
        super().__init__(x, y, radio)

    def calcular_area(self):
        return  4 * super().calcular_area()

    def calcular_volumen(self):
        volumen =  (4/3) * super().calcular_area() * self.radio ** 3
        return volumen
 