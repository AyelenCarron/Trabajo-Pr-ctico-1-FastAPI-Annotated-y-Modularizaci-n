from fastapi import APIRouter, HTTPException, Body, Path, Query #importamos las clases y funciones necesarias de FastAPI para crear rutas, manejar excepciones, y definir parámetros de entrada
from pydantic import BaseModel, Field #importamos BaseModel y Field de Pydantic para definir modelos de datos y validar los campos de entrada
from typing_extensions import Annotated #importamos Annotated de typing_extensions para agregar anotaciones a los parámetros de entrada

router = APIRouter(prefix="/users", tags=["usuarios"]) #creamos un router para los endpoints relacionados con usuarios, con un prefijo "/users" y una etiqueta "usuarios" para organizar la documentación de la API

db_usuarios = [] #creamos una lista vacía para simular una base de datos de usuarios, donde almacenaremos los usuarios registrados en la API

class Usuario(BaseModel):#definimos un modelo de datos para los usuarios utilizando Pydantic, con campos para el nombre de usuario y la edad, y validaciones para asegurar que el nombre de usuario tenga al menos 5 caracteres y la edad sea mayor o igual a 18
    username : str = Field(min_length=5)
    edad: int = Field(ge=18)
    
@router.post("/")
async def registrar_usuario(usuario: Annotated[Usuario, Body()]): #funcion para registrar un nuevo usuario,
    for usuario_existente in db_usuarios:
        if usuario_existente["username"] == usuario.username: 
            raise HTTPException(status_code=400, detail="El nombre de usuario ya existe, hay que recorrer la lista primero)") #verificamos que el nombre de usuario no esté duplicado y si es así lazamos un error 400 con un mensaje de detalle
    nuevo_usuario = usuario.model_dump() #Convertimos los datos validados del modelo Pydantic a un diccionario estándar de Python
    nuevo_usuario["id"] = len(db_usuarios) + 1   #Se genera un ID incremental único basado en la cantidad actual de usuarios en la lista
    db_usuarios.append(nuevo_usuario) #Guarda el nuevo usuario en la lista de la base de datos y retorna la respuesta de éxito.
    return {"message": "Usuario registrado exitosamente", "usuario": nuevo_usuario}
        
@router.get("/{user_id}") #funcion para obtener un usuario por su ID, con validaciones para asegurar que el ID sea un número entero positivo y que la categoría tenga al menos 3 caracteres. Si el usuario no se encuentra, se lanza una excepción HTTP 404 con un mensaje de detalle.
async def obtener_usuario(user_id: Annotated[int, Path(gt=0)], 
        categoria: Annotated[str, Query(min_length=3)]="general"):
    
    for usuario_existente in db_usuarios:
        if usuario_existente["id"] == user_id:
            return {"usuario": usuario_existente, "categoria": categoria}
    raise HTTPException(status_code=404, detail="Usuario no encontrado")    
    
