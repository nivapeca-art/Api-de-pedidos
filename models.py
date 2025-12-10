import json
from typing import List

DATA_FILE = "data.json"

# ----------- PRODUCTOS -----------
class Producto:
    def __init__(self, id: int, nombre: str, precio: float):
        self.id = id
        self.nombre = nombre
        self.precio = precio

class ProductoNode:
    def __init__(self, producto: Producto):
        self.producto = producto
        self.left = None
        self.right = None

class ProductoBST:
    def __init__(self):
        self.root = None

    def insertar(self, producto: Producto):
        if not self.root:
            self.root = ProductoNode(producto)
        else:
            self._insert(self.root, producto)

    def _insert(self, node: ProductoNode, producto: Producto):
        if producto.id < node.producto.id:
            if node.left:
                self._insert(node.left, producto)
            else:
                node.left = ProductoNode(producto)
        elif producto.id > node.producto.id:
            if node.right:
                self._insert(node.right, producto)
            else:
                node.right = ProductoNode(producto)
        else:
            # Reemplaza si el ID ya existe
            node.producto = producto

    def buscar(self, id: int):
        return self._buscar(self.root, id)

    def _buscar(self, node: ProductoNode, id: int):
        if not node:
            return None
        if id == node.producto.id:
            return node.producto
        elif id < node.producto.id:
            return self._buscar(node.left, id)
        else:
            return self._buscar(node.right, id)

    def inorder(self, node=None, result=None):
        if result is None:
            result = []
        if node is None:
            node = self.root
        if node.left:
            self.inorder(node.left, result)
        result.append(node.producto)
        if node.right:
            self.inorder(node.right, result)
        return result

# ----------- PEDIDOS -----------
class Pedido:
    def __init__(self, id: int, productos: List[Producto]):
        self.id = id
        self.productos = productos

class PedidoNode:
    def __init__(self, pedido: Pedido):
        self.pedido = pedido
        self.next = None

class PedidoLista:
    def __init__(self):
        self.head = None

    def agregar(self, pedido: Pedido):
        node = PedidoNode(pedido)
        node.next = self.head
        self.head = node

    def buscar(self, id: int):
        current = self.head
        while current:
            if current.pedido.id == id:
                return current.pedido
            current = current.next
        return None

    def eliminar(self, id: int):
        prev = None
        current = self.head
        while current:
            if current.pedido.id == id:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                return True
            prev = current
            current = current.next
        return False

    def listar(self):
        pedidos = []
        current = self.head
        while current:
            pedidos.append(current.pedido)
            current = current.next
        return pedidos

# ----------- PERSISTENCIA JSON -----------
def guardar_data(productos_bst: ProductoBST, pedidos_lista: PedidoLista):
    productos = [{"id": p.id, "nombre": p.nombre, "precio": p.precio} 
                 for p in productos_bst.inorder()]
    pedidos = [{"id": p.id, "productos": [vars(prod) for prod in p.productos]} 
               for p in pedidos_lista.listar()]
    data = {"productos": productos, "pedidos": pedidos}
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def cargar_data(productos_bst: ProductoBST, pedidos_lista: PedidoLista):
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
        for prod in data.get("productos", []):
            productos_bst.insertar(Producto(prod["id"], prod["nombre"], prod["precio"]))
        for ped in data.get("pedidos", []):
            productos = [Producto(p["id"], p["nombre"], p["precio"]) for p in ped["productos"]]
            pedidos_lista.agregar(Pedido(ped["id"], productos))
    except FileNotFoundError:
        pass
