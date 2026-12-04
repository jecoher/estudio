from fastapi import APIRouter
from fastapi import HTTPException

router = APIRouter(
    prefix='/productos',
    tags=['Productos']
)

PRODUCTOS = [
        {"id": 1, "nombre": "CEMENTO", "categoria": "CONSTRUCCION"},
        {"id": 2, "nombre": "ARENA", "categoria": "CONSTRUCCION"},
        {"id": 3, "nombre": "CAL", "categoria": "CONSTRUCCION"},
        {"id": 4, "nombre": "PINTURA", "categoria": "ACABADOS"},
        {"id": 5, "nombre": "TORNILLOS", "categoria": "FERRETERIA"}
    ]

@router.get('/')
def listar_prodcutos(categoria: str | None = None, limite: int = 10):
    resultado = PRODUCTOS
    if categoria is not None:
        resultado = [ 
            producto for producto in PRODUCTOS
            if producto['categoria'].lower() == categoria.lower()
        ]
    return resultado[:limite]

@router.get('/{producto_id}')
def obtener_producto_id(producto_id:int):
    for producto in PRODUCTOS:
        if producto['id'] == producto_id:
            return producto

    raise HTTPException(
        status_code=404,
        detail="Producto no encontrado"
    )
