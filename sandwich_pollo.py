from sandwich import Sandwich

class SandwichPollo(Sandwich):
    def __init__(self, nombre, precio, ingredientes, es_combo,tipo_pollo):
        super().__init__(nombre, precio, ingredientes, es_combo)
        self.tipo_pollo = tipo_pollo

    def obtenerSalsa(self):
        if self.tipo_pollo.lower() == "crispy":
            return "Salsa BBQ"
        if self.tipo_pollo.lower() == "grillado":
            return "Salsa de ajo"
        return "Ketchup"