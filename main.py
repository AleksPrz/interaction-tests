from shop import Producto, Carrito

def main():
    carrito = Carrito()

    arroz = Producto("Arroz", 16.00)
    pan = Producto("Pan", 12.00)
    leche = Producto("Leche", 37.00)
    huevo = Producto("Huevo", 3.5)

    carrito.agregar_producto(arroz)
    carrito.agregar_producto(pan)
    carrito.agregar_producto(leche)
    carrito.agregar_producto(huevo, 8)

    print(carrito.calcular_costo_total())
    print(carrito.productos)

if __name__ == "__main__":
    main()