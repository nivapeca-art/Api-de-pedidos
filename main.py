from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from models import Producto, ProductoBST, Pedido, PedidoLista, guardar_data, cargar_data

app = FastAPI()

# Instancias globales
productos_bst = ProductoBST()
pedidos_lista = PedidoLista()
pedido_counter = 1

# ----------- CARGAR DATOS EXISTENTES -----------
cargar_data(productos_bst, pedidos_lista)

# Ajustar contador de pedidos
if pedidos_lista.head:
    p = pedidos_lista.head
    max_id = 0
    while p:
        if p.pedido.id > max_id:
            max_id = p.pedido.id
        p = p.next
    pedido_counter = max_id + 1

# ----------- MODELOS Pydantic -----------
class ProductoModel(BaseModel):
    id: int
    nombre: str
    precio: float

class PedidoModel(BaseModel):
    productos_ids: List[int]

# ----------- ENDPOINTS PRODUCTOS -----------
@app.post("/producto/")
def crear_producto(producto: ProductoModel):
    nuevo_producto = Producto(producto.id, producto.nombre, producto.precio)
    productos_bst.insertar(nuevo_producto)
    guardar_data(productos_bst, pedidos_lista)
    return {"mensaje": "Producto creado", "producto": vars(nuevo_producto)}

@app.get("/producto/{id}")
def obtener_producto(id: int):
    producto = productos_bst.buscar(id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return vars(producto)

@app.get("/productos/")
def listar_productos():
    return [{"id": p.id, "nombre": p.nombre, "precio": p.precio} for p in productos_bst.inorder()]

# ----------- ENDPOINT BST VISUAL -----------
def imprimir_bst_texto(node, nivel=0, resultado=None):
    if resultado is None:
        resultado = []
    if node is not None:
        imprimir_bst_texto(node.right, nivel + 1, resultado)
        resultado.append("    " * nivel + f"{node.producto.id} {node.producto.nombre}")
        imprimir_bst_texto(node.left, nivel + 1, resultado)
    return resultado

@app.get("/productos/bst_texto/")
def ver_bst_texto():
    lineas = imprimir_bst_texto(productos_bst.root)
    return {"bst": lineas}

# ----------- ENDPOINTS PEDIDOS -----------
@app.post("/pedido/")
def crear_pedido(pedido: PedidoModel):
    global pedido_counter
    productos = [productos_bst.buscar(pid) for pid in pedido.productos_ids]
    if None in productos:
        raise HTTPException(status_code=404, detail="Algunos productos no existen")
    nuevo_pedido = Pedido(pedido_counter, productos)
    pedido_counter += 1
    pedidos_lista.agregar(nuevo_pedido)
    guardar_data(productos_bst, pedidos_lista)
    return {"mensaje": "Pedido creado", "pedido_id": nuevo_pedido.id}

@app.get("/pedido/{id}")
def obtener_pedido(id: int):
    pedido = pedidos_lista.buscar(id)
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return {"id": pedido.id, "productos": [vars(p) for p in pedido.productos]}

@app.put("/pedido/{id}")
def actualizar_pedido(id: int, pedido: PedidoModel):
    pedido_existente = pedidos_lista.buscar(id)
    if not pedido_existente:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    productos = [productos_bst.buscar(pid) for pid in pedido.productos_ids]
    if None in productos:
        raise HTTPException(status_code=404, detail="Algunos productos no existen")
    pedido_existente.productos = productos
    guardar_data(productos_bst, pedidos_lista)
    return {"mensaje": "Pedido actualizado", "pedido_id": id}

@app.delete("/pedido/{id}")
def eliminar_pedido(id: int):
    if not pedidos_lista.eliminar(id):
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    guardar_data(productos_bst, pedidos_lista)
    return {"mensaje": "Pedido eliminado"}

@app.get("/pedidos/")
def listar_pedidos():
    pedidos = pedidos_lista.listar()
    return [{"id": p.id, "productos": [vars(prod) for prod in p.productos]} for p in pedidos]
