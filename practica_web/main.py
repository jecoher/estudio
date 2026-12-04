from fastapi import FastAPI
from routers.productos import router as productos_router

app = FastAPI()

@app.get('/')
def inicio():
    return {'mensaje': 'Mi primer API'}

app.include_router(productos_router)