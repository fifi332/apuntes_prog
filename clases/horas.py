class Horas:
    def __init__(self, hora, minutos, segundos):
        self.hora = hora
        self.minutos = minutos
        self.segundos = segundos

    def setHoras(self,hora):
        self.hora = hora % 24

    def setMinutos(self,minutos):
        self.minutos = minutos % 60

    def setSegundos(self, segundos):
        self.segundos = segundos % 60


    def getHoras(self):
        return self.hora

    def getMinutos(self):
        return self.minutos

    def getSegundos(self):
        return self.segundos


    def incrementarSegundos(self, cantidad):
        total = self.hora * 3600 + self.minutos * 60 + self.segundos
        total += cantidad

        total %= 24 * 3600

        self.hora = total // 3600
        self.minutos = (total % 3600) // 60
        self.segundos = total % 60


    def incrementarMinutos(self, cantidad):
        self.incrementarSegundos(cantidad * 60)

    def incrementarHoras(self, cantidad):
        self.incrementarSegundos(cantidad * 3600)

    def mostrarFormato12Horas(self):
        suf = "AM" if self.hora < 12 else "PM"
        hora_12 = self.hora % 12
        if hora_12 == 0:
            hora_12 = 12

        h = str(hora_12) if hora_12 < 10 else str(hora_12)
        m =  str(self.minutos) if self.minutos < 10 else str(self.minutos)
        s = str(self.segundos) if self.segundos < 10 else str(self.segundos)

        return h + ":" + m + ":" + s + " " + suf


h = Horas(12, 20, 30)

h.incrementarSegundos(5)
h.incrementarMinutos(5)
h.incrementarHoras(0)

print(h.mostrarFormato12Horas())
