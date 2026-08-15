from fastapi import APIRouter, HTTPException, Body, Path, Query, status #importamos las clases y funciones necesarias de FastAPI para crear rutas, manejar excepciones, y definir parámetros de entrada
from typing_extensions import Annotated #importamos Annotated de typing_extensions para agregar anotaciones a los parámetros de entrada
from app.usuarios.schemas import Usuario  #importamos el modelo de datos Usuario desde el archivo schemas.py para usarlo en las rutas de la API
from app.database import db_usuarios #importamos la lista de usuarios desde el archivo database.py para simular una base de datos en memoria

router = APIRouter(prefix="/users", tags=["usuarios"]) #creamos un router para los endpoints relacionados con usuarios, con un prefijo "/users" y una etiqueta "usuarios" para organizar la documentación de la API
#creamos una lista vacía para simular una base de datos de usuarios, donde almacenaremos los usuarios registrados en la API


@router.post("/", status_code= status.HTTP_201_CREATED) #funcion para registrar un nuevo usuario, con un código de estado 201 para indicar que se ha creado un recurso exitosamente
async def registrar_usuario(usuario: Annotated[Usuario, Body()]): #funcion para registrar un nuevo usuario,
    
    for usuario_existente in db_usuarios:
        if usuario_existente["username"] == usuario.username: 
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail= "El usuario ya está registrado") #verificamos que el nombre de usuario no esté duplicado y si es así lazamos un error 400 con un mensaje de detalle
    
    nuevo_usuario = usuario.model_dump() #Convertimos los datos validados del modelo Pydantic a un diccionario estándar de Python
    nuevo_usuario["id"] = len(db_usuarios) + 1   #Se genera un ID incremental único basado en la cantidad actual de usuarios en la lista
    db_usuarios.append(nuevo_usuario) #Guarda el nuevo usuario en la lista de la base de datos y retorna la respuesta de éxito.
    return {
        "mensaje": "Usuario registrado exitosamente", 
        "usuario": nuevo_usuario,
    }       
    
    
    
    
    
@router.get("/{user_id}", status_code=status.HTTP_200_OK) #funcion para obtener un usuario por su ID, con validaciones para asegurar que el ID sea un número entero positivo y que la categoría tenga al menos 3 caracteres. Si el usuario no se encuentra, se lanza una excepción HTTP 404 con un mensaje de detalle.
async def obtener_usuario(user_id: Annotated[int, Path(gt=0)], 
        busqueda: Annotated[str, Query(min_length=3)]="general"):
    
    for usuario_existente in db_usuarios:
        if usuario_existente["id"] == user_id:
            return {
                "usuario": usuario_existente, 
                "username": usuario_existente["username"],
                "edad": usuario_existente["edad"],
                "busqueda": busqueda
            }
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")    

