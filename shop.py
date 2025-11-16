class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

import validacion

class Carrito:
    def __init__(self, costo=0, productos=[]):
        self._costo = costo
        self.productos = productos
    
    def calcular_costo_total(self) -> float:
        return self._costo

    def agregar_producto(self, producto: Producto, cantidad: int = 1):
        # El elemento 0 es el booleano
        if validacion.validar_nombre_producto(producto)[0]:
            self.productos.append(producto.nombre)

        if validacion.validar_precio_producto(producto)[0]:
            if validacion.validar_cantidad(cantidad)[0]:
                self._costo += producto.precio * cantidad

        # if not producto.precio:
        #     raise ValueError("El precio no puede ser nulo")
        # if type(producto.precio) != float:
        #     raise TypeError("El precio debe ser de tipo flotante")
        # if type(cantidad) != int:
        #     raise TypeError("La cantidad debe ser un entero")
        