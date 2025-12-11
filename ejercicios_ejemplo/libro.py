class Libro:
    def __init__(self, titulo, autor, ano, numPaginas, valoracion):
        self._titulo = titulo
        self._autor = autor
        self._ano = ano
        self._numPaginas = numPaginas
        self._valoracion = valoracion

    # Getters
    def getTitulo(self):
        return self._titulo

    def getAutor(self):
        return self._autor

    def getAno(self):
        return self._ano

    def getNumPaginas(self):
        return self._numPaginas

    def getValoracion(self):
        return self._valoracion

    # Setters
    def setTitulo(self, titulo):
        self._titulo = titulo

    def setAutor(self, autor):
        self._autor = autor

    def setAno(self, ano):
        self._ano = ano

    def setNumPaginas(self, numPaginas):
        self._numPaginas = numPaginas

    def setValoracion(self, valoracion):
        self._valoracion = valoracion

    def amosarLibro(self):
        return "Título: " + self._titulo + ", Autor: " + self._autor + \
               ", Ano: " + str(self._ano) + ", Páxinas: " + str(self._numPaginas) + \
               ", Valoración: " + str(self._valoracion) + "/5"


class Principal:
    @staticmethod
    def main():
        libro = Libro("O Señor dos Aneis", "Tolkien", 1954, 1178, 5)
        print(libro.amosarLibro())


if __name__ == "__main__":
    Principal.main()