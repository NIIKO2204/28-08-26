from sandwich_pollo import SandwichPollo
from sandwich_carne import Sandwich_carne
from pedido import Pedido
from sandwich import Sandwich

def main():
    # CREAR OBJETVO SANDWICH

    sandP = SandwichPollo("pollo crispy",5000,"pollo pechuga tomate y pan",True,"CRISPY")

    # CREAR OBJETO SANDWICH DE CARNE
    sandC = Sandwich_carne("hamburguesa",5000,"Carne vacuno lechuga y tomate y palta",False,"HAMBURGUESA")

    Pedido1 =Pedido(1)
    Pedido1.agregar_sandwich(sandP)
    Pedido1.agregar_sandwich(sandC)
    print("---SANDWICH DE POLLO")
    print("Informacion:",sandP.obtenerDescripcion())
    print("Precio:",sandP.obtenerPrecioFinal())
    print("Agregado",sandP.obtenerSalsa())
if __name__ == "__main__":
    main()