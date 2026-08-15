from fastapi import APIRouter, Depends, Body, status # importamos Body para recibir el producto en el cuerpo de la solicitud
from typing_extensions import Annotated       # importamos Annotated para combinar el modelo con las dependencias de seguridad
from app.productos.dependencies import verify_api_token     # importamos la función de verificación del token desde el módulo de dependencias
from app.productos.schemas import Producto  # importamos el modelo de datos Producto desde el módulo de esquemas
from app.database import db_productos




router = APIRouter(prefix="/products", tags=["products"]) # Creamos un router específico para productos con un prefijo y etiquetas para la documentación



@router.post("/", status_code= status.HTTP_201_CREATED)  # Endpoint para agregar un nuevo producto, protegido por el token de autenticación
async def agregar_productos(producto: Annotated[Producto, Body()], 
    token: Annotated[str, Depends(verify_api_token)]):
    
    nuevo_producto = producto.model_dump() # Convertimos el modelo de Pydantic a un diccionario para su procesamiento
    db_productos.append(nuevo_producto)


    return {
        "mensaje": f"Producto '{producto.nombre}' con precio {producto.precio} agregado exitosamente."
    }


@router.get("/list") # Endpoint para listar productos, también protegido por el token de autenticación
async def listar_productos(token: Annotated[str, Depends(verify_api_token)]):#  Agregamos la dependencia de seguridad para verificar el token antes de acceder a este endpoint
    return {
        "productos": db_productos, 
        "nota": "Este endpoint está protegido globalmente"
    } # Devolvemos una lista de productos de ejemplo junto con una nota indicando que el endpoint está protegido globalmente
