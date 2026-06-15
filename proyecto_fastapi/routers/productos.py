from fastapi import APIRouter, Depends, Body  # importamos Body para recibir el producto en el cuerpo de la solicitud
from pydantic import BaseModel, Field         # importamos Field para agregar validaciones a los campos del modelo
from typing_extensions import Annotated       # importamos Annotated para combinar el modelo con las dependencias de seguridad
from dependencies import verify_api_token     # importamos la función de verificación del token desde el módulo de dependencias

router = APIRouter(prefix="/products", tags=["products"]) # Creamos un router específico para productos con un prefijo y etiquetas para la documentación

class Producto(BaseModel):  # Definimos un modelo de datos para los productos utilizando Pydantic
    nombre: str = Field(min_length=3)
    precio: float

@router.post("/")  # Endpoint para agregar un nuevo producto, protegido por el token de autenticación
async def agregar_productos(producto: Annotated[Producto, Body()], 
    token: Annotated[str, Depends(verify_api_token)]):
    
    nuevo_prod = producto.model_dump() # Convertimos el modelo de Pydantic a un diccionario para su procesamiento

    return {"mensaje": f"Producto '{producto.nombre}' con precio {producto.precio} agregado exitosamente."}


@router.get("/list") # Endpoint para listar productos, también protegido por el token de autenticación
async def listar_productos(token: Annotated[str, Depends(verify_api_token)]):#  Agregamos la dependencia de seguridad para verificar el token antes de acceder a este endpoint
    return {"productos": ["Producto A", "Producto B"], "nota": "Este endpoint está protegido globalmente"} # Devolvemos una lista de productos de ejemplo junto con una nota indicando que el endpoint está protegido globalmente
