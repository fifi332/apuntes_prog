class produto:
    def __init__(self, nome, prezo, cantidad_stock):
        self.nome = nome
        self.prezo = prezo
        self.cantidade_stock = cantidad_stock

    def getStock(self):
        return self.cantidade_stock

    def incrementarStock(self, cantidade):
        self.cantidade_stock += cantidade

    def decrementarStock(self, cantidade):
        self.cantidade_stock -= cantidade

    def engadirPedido(self, cantidade):
        if cantidade > self.cantidade_stock:
            print("No hay")
            return None
        self.cantidade_stock -= cantidade
        return cantidade * self.prezo


class cliente:
    def __init__(self, nome, email, direccion, cp):
        self.nome = nome
        self.email = email
        self.direccion = direccion
        self.cp = cp


class pedido:
    def __init__(self, lista_produtos, cliente, data):
        self.lista_produtos = lista_produtos
        self.cliente = cliente
        self.data = data

    def getData(self):
        return self.data

    def getCliente(self):
        return self.cliente

    def engadirProduto(self, produto, cantidade):
        if produto.decrementarStock(cantidade):
            self.lista_produtos.append((produto, cantidade))

    def eliminarProduto(self, produto):
        self.lista_produtos.remove(produto)

    def calculoPrezoTotal(self):
        total = 0
        for produto, cantidade in self.lista_produtos:
            total += produto.prezo * cantidade
        return total

#otraforma
    #def calcularPrezoTolal(self):
    #   total = 0
    #   for entrada in self.listaPedido:
    #       total = total + entrada[1] * entrada[0].getprezo()
    #
    #comprobar:
    #
    #p=Pedido (cliente ('Manu','aaa@gmail.com',...)0)
    #peras=Produto('Pera',2.5,100)
    #laranxas=Produto('laran',2,100)
    #
    #p.engadirProduto(Pera,2)
    #p.engadirProduto (laran,5)
    #
    #print(p.calculoPrezoTotal())


    def calculoIVE(self, ive=0.21):
        return self.calculoPrezoTotal() * ive

    def mostrarListaProdutos(self):
        for produto, cantidade in self.lista_produtos:
            print(produto.nome + " Prezo: " + str(produto.prezo) + "€ Cantidade: " + str(cantidade))



p1 = produto("Lapiz", 1.20, 100)
p2 = produto("Caderno", 3.50, 50)
p3 = produto("Carpeta", 2.00, 20)

c1 = cliente("Ana", "ana@example.com", "casa", "36201")

pedido1 = pedido([], c1, "12/12/2025")

pedido1.engadirProduto(p1, 3)
pedido1.engadirProduto(p2, 2)
pedido1.engadirProduto(p3, 1)

print("lista de produtos:")
pedido1.mostrarListaProdutos()

print("\nPrezo total:", pedido1.calculoPrezoTotal(), "€")

print("IVE (21%):", pedido1.calculoIVE(), "€")