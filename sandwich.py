class Sandwich:
    def __init__(self,nombre,precio,ingredientes,es_combo):
        self.nombre = nombre
        self.precio = precio
        self.ingredientes = ingredientes
        self.es_combo = es_combo

    def obtenerPrecioFinal(self):
        if self.es_combo:
            return self.precio + 2000
        return self.precio

    def obtenerDescripcion(self):
        print("Descripcion:")
        return f"Nombre:{self.nombre}, Ingredientes:{self.ingredientes}"   