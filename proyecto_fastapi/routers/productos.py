from fastapi import APIRouter, Depends, Body
from pydantic import BaseModel, Field
from typing_extensions import Annotated
from dependencies import verify_api_token

router = APIRouter(prefix="/products", tags=["products"])

class Producto(BaseModel):
    nombre: str 
    precio: float

@router.post("/")
async def agregar_productos(producto: Annotated[Producto, Body()], 
    token: Annotated[str, Depends(verify_api_token)]):
    
    nuevo_prod = producto.model_dump()

    return {"mensaje": f"Producto '{producto.nombre}' con precio {producto.precio} agregado exitosamente."}


@router.get("/list")
async def listar_productos():
    return {"productos": ["Producto A", "Producto B"], "nota": "Este endpoint está protegido globalmente"}

