from fastapi import APIRouter, HTTPException, Body, Path, Query
from pydantic import BaseModel, Field
from typing_extensions import Annotated


router = APIRouter(prefix="/users", tags=["usuarios"])

db_usuarios = [] 

class Usuario(BaseModel):
    username : str = Field(min_length=5)
    edad: int = Field(ge=18)
    
@router.post("/")
async def registrar_usuario(usuario: Annotated[Usuario, Body()]):
    for usuario_existente in db_usuarios:
        if usuario_existente["username"] == usuario.username:
            raise HTTPException(status_code=400, detail="El nombre de usuario ya existe, hay que recorrer la lista primero)")
    nuevo_usuario = usuario.model_dump()
    nuevo_usuario["id"] = len(db_usuarios) + 1
    db_usuarios.append(nuevo_usuario)
    return {"message": "Usuario registrado exitosamente", "usuario": nuevo_usuario}
        
@router.get("/{user_id}")
async def obtener_usuario(user_id: Annotated[int, Path(gt=0)], 
        categoria: Annotated[str, Query(min_length=3)]="general"):
    
    for usuario_existente in db_usuarios:
        if usuario_existente["id"] == user_id:
            return {"usuario": usuario_existente, "categoria": categoria}
    raise HTTPException(status_code=404, detail="Usuario no encontrado")    
    
