import sys
import os

# Agrega la carpeta principal al camino de búsqueda de Python
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import crud


def test_create_product():
    product = {"id": 1, "name": "Laptop", "price": 1200}
    result = crud.create_product(product)
    assert result["name"] == "Laptop"


def test_read_products():
    products = crud.read_products()
    assert isinstance(products, list)


def test_update_product():
    # Aseguramos que exista el producto 1 antes de actualizarlo
    crud.create_product({"id": 1, "name": "Laptop", "price": 1200})
    updated = crud.update_product(1, {"price": 1000})
    assert updated["price"] == 1000


def test_delete_product():
    result = crud.delete_product(1)
    assert result is True