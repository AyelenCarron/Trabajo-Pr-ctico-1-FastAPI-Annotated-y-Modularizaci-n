from pydantic import BaseModel, Field #importamos BaseModel y Field de Pydantic para definir modelos de datos y validar los campos de entrada



class Usuario(BaseModel):#definimos un modelo de datos para los usuarios utilizando Pydantic, con campos para el nombre de usuario y la edad, y validaciones para asegurar que el nombre de usuario tenga al menos 5 caracteres y la edad sea mayor o igual a 18
    username : str = Field(min_length=5)
    edad: int = Field(ge=18)
    