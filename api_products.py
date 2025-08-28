from fastapi import FastAPI, HTTPException
import json
import os

app = FastAPI()

# Ruta correcta al archivo
PRODUCTS_PATH = os.path.join(os.path.dirname(__file__), "../companies/hdcompany/data/products.json")

def cargar_productos():
    with open(PRODUCTS_PATH, encoding="utf-8") as f:
        return json.load(f)

@app.get("/products")
def obtener_productos():
    productos = cargar_productos()
    return productos

@app.get("/products/{product_id}")
def obtener_producto(product_id: int):
    productos = cargar_productos()
    for producto in productos:
        if producto["id"] == product_id:
            return producto
    raise HTTPException(status_code=404, detail="Producto no encontrado")