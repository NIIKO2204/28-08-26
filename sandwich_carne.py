from sandwich import Sandwich

class Sandwich_carne(Sandwich):
    def __init__(self, nombre, precio, ingredientes, es_combo,tipo_carne):
        super().__init__(nombre, precio, ingredientes, es_combo)
        self.tipo_carne = tipo_carne

    def obtenerAcompanamiento(self):
        if self.tipo_carne.lower() == "hamburguesa":
            return "Papas fritas"
        if self.tipo_carne.lower() == "churrasco":
            return "Papas duquesas"
