from pydantic import BaseModel, Field         # importamos Field para agregar validaciones a los campos del modelo


class Producto(BaseModel):  # Definimos un modelo de datos para los productos utilizando Pydantic
    nombre: str = Field(min_length=3)
    precio: float