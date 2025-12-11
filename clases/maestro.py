from circulo import Circulo

class Cilindro(Circulo):
    def __init__(self, x, y, radio, altura):
        super().__init__(x, y, radio)
        self.altura = abs(altura)

    def calcular_area(self):
        return super().calcular_area() * 2 + super().calcular_perimetro() * self.altura

    def calcular_volumen(self):
        volume =  super().calcular_area() * self.altura

cil = Cilindro(3,2, 3, 5)

print(cil.calcular_area())

