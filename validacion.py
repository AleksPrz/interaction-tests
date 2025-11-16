from shop import Producto

def validar_nombre_producto(producto: Producto) -> tuple[bool, str]:
    nombre = producto.nombre

    # El nombre es nulo
    if nombre is None:
        return False, 'El nombre no puede ser nulo'
    
    # El nombre no es de tipo string
    if not isinstance(nombre, str):
        return False, 'El nombre debe ser de tipo string'
    
    # El nombre es un string vacío
    if len(nombre) == 0:
        return False, 'El nombre no puede ser un string vacío'
    
    return True, 'Nombre válido'

def validar_precio_producto(producto: Producto) -> tuple[bool, str]:
    precio = producto.precio

    # El precio es nulo
    if precio is None:
        return False, 'El precio no puede ser nulo'
    
    # El precio no es de tipo float
    if not isinstance(precio, float):
        return False, 'El precio debe ser de tipo float'
    
    # El precio es 0
    if precio == 0.0:
        return False, 'El precio no puede ser 0'
    
    return True, 'Precio válido'

def validar_cantidad(cantidad: int) -> tuple[bool, str]:
    if cantidad is None:
        return False, 'La cantidad no puede ser nula'
    
    # La cantidad no es un entero
    if not isinstance(cantidad, int):
        return False, 'La cantidad debe ser de tipo int'

    # La cantidad es 0
    if cantidad == 0:
        return False, 'La cantidad no puede ser 0'
    
    return True, 'Cantidad válida'
