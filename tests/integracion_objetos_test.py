""" import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shop import Producto, Carrito
import pytest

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

def test_error_precio_nulo():
    carrito = Carrito()
    p = Producto("Azúcar", 0)

    with pytest.raises(ValueError):
        carrito.agregar_producto(p)

def test_error_tipo_precio():
    carrito = Carrito()
    p = Producto("Aceite", "25.00")

    with pytest.raises(TypeError):
        carrito.agregar_producto(p) """