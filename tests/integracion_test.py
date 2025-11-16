import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shop import Producto, Carrito
from validacion import (
    validar_nombre_producto,
    validar_precio_producto,
    validar_cantidad
)

# -------------------------------
# Tests de validar_nombre_producto
# -------------------------------

def test_nombre_nulo():
    p = Producto(nombre=None, precio=10.0)
    valido, msg = validar_nombre_producto(p)
    assert valido is False
    assert msg == "El nombre no puede ser nulo"

def test_nombre_no_string():
    p = Producto(nombre=123, precio=10.0)
    valido, msg = validar_nombre_producto(p)
    assert valido is False
    assert msg == "El nombre debe ser de tipo string"

def test_nombre_vacio():
    p = Producto(nombre="", precio=10.0)
    valido, msg = validar_nombre_producto(p)
    assert valido is False
    assert msg == "El nombre no puede ser un string vacío"

def test_nombre_valido():
    p = Producto(nombre="Manzana", precio=10.0)
    valido, msg = validar_nombre_producto(p)
    assert valido is True
    assert msg == "Nombre válido"


# -------------------------------
# Tests de validar_precio_producto
# -------------------------------

def test_precio_nulo():
    p = Producto(nombre="Manzana", precio=None)
    valido, msg = validar_precio_producto(p)
    assert valido is False
    assert msg == "El precio no puede ser nulo"

def test_precio_no_float():
    p = Producto(nombre="Manzana", precio="10")
    valido, msg = validar_precio_producto(p)
    assert valido is False
    assert msg == "El precio debe ser de tipo float"

def test_precio_cero():
    p = Producto(nombre="Manzana", precio=0.0)
    valido, msg = validar_precio_producto(p)
    assert valido is False
    assert msg == "El precio no puede ser 0"

def test_precio_valido():
    p = Producto(nombre="Manzana", precio=15.5)
    valido, msg = validar_precio_producto(p)
    assert valido is True
    assert msg == "Precio válido"


# -----------------------
# Tests de validar_cantidad
# -----------------------

def test_cantidad_nula():
    valido, msg = validar_cantidad(None)
    assert valido is False
    assert msg == "La cantidad no puede ser nula"

def test_cantidad_no_int():
    valido, msg = validar_cantidad("5")
    assert valido is False
    assert msg == "La cantidad debe ser de tipo int"

def test_cantidad_cero():
    valido, msg = validar_cantidad(0)
    assert valido is False
    assert msg == "La cantidad no puede ser 0"

def test_cantidad_valida():
    valido, msg = validar_cantidad(5)
    assert valido is True
    assert msg == "Cantidad válida"

def test_productos_agregados():
    carrito = Carrito()
    
    arroz = Producto("Arroz", 16.00)
    leche = Producto("Leche", 37.00)
    huevo = Producto("Huevo", 3.5)

    carrito.agregar_producto(arroz)
    carrito.agregar_producto(leche)
    carrito.agregar_producto(huevo, 8)

    assert carrito.productos == ["Arroz", "Leche", "Huevo"]
    assert carrito.calcular_costo_total() == 81.00