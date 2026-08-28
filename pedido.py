class Pedido:
    def __init__(self,numero):
        self.numero = numero
        self.lista_sandwich = []

    def agregar_sandwich(self,lista):
        self.lista_sandwich.append(lista)

    def obtener_cantidad(self):
        return len(self.lista_sandwich)

    def calcular_total(self):
        total = 0
        for sandwich in self.lista_sandwich:
            total += sandwich.obtenerPrecioFinal()
        return total