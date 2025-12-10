# Gestión de Productos y Pedidos

Este proyecto es un sistema básico (aunque se me complicó mucho) de gestión de productos y pedidos desarrollado en **Python**. Permite **crear, leer, actualizar y eliminar productos y pedidos**, usando estructuras de datos tipo matriz y **archivos JSON** para el almacenamiento. Además, incluye una **API simple** para manejar los datos mediante endpoints HTTP.

---

## Características

- CRUD de productos  
- CRUD de pedidos  
- Almacenamiento de datos en archivos JSON  
- Endpoints HTTP para manejo de productos y pedidos (usando FastAPI)  
- Manejo de IDs automáticos  
- Estructura modular con clases y funciones separadas  

---

## Requisitos

- Python 3.9 o superior  
- FastAPI  
- Uvicorn  
- (Opcional) Postman para probar la API  

### Instalación de dependencias

```bash
pip install fastapi uvicorn

# Crear entorno virtual
python -m venv venv

# Activar en Windows
venv\Scripts\activate

### Ejecutar 
uvicorn app.main:app --reload

## Ejemplos

Crear un producto

POST http://localhost:8000/producto/

Body → raw → JSON

{
    "id": 3,
    "nombre": "Queso",
    "precio": 5000
}

Consultar un producto por ID

GET http://localhost:8000/producto/1

Crear un pedido

POST http://localhost:8000/pedido/

Body → raw → JSON

{
    "id": 5,
    "productos": [
        {
            "id": 1,
            "nombre": "Leche",
            "precio": 3500
        },
        {
            "id": 2,
            "nombre": "Pan",
            "precio": 1200
        }
    ]
}

Consultar un pedido por ID

GET http://localhost:8000/pedido/4

Actualizar un pedido

PUT http://localhost:8000/pedido/3

Body → raw → JSON

{
    "productos": [
        {
            "id": 1,
            "nombre": "Leche",
            "precio": 3500
        },
        {
            "id": 2,
            "nombre": "Pan Integral",
            "precio": 1500
        }
    ]
}

Eliminar un pedido

DELETE http://localhost:8000/pedido/2

Conclusión

Aplicar lo aprendido en este proyecto fue una experiencia buena pero desafiante. Logré entender la teoría, pero al aplicarla en la práctica encontré varias dificultades. Por ejemplo, aunque en Postman podía ver los pedidos realizados, no siempre podía crear nuevos pedidos, y tuve que leer documentación y apoyarme en varios recursos para intentar solucionarlo.

Aunque este proyecto no es perfecto y no se relaciona completamente con mi área principal, intenté dar lo mejor de mí y presentar algo funcional. Esta experiencia me motiva a seguir practicando, entender mejor los conceptos y adaptarlos a futuros proyectos.