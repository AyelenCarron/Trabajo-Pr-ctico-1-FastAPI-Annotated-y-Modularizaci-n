from fastapi import HTTPException, Query # Importamos Query para usarlo en la función de verificación del token
from typing_extensions import Annotated # Importamos Annotated para poder usarlo en la función de verificación del token

def verify_api_token(token: Annotated[str, Query()]): # Definimos la función de verificación del token, que recibe un token como parámetro.
    if token != "nivel-intermedio-2026":
        raise HTTPException(status_code=401, detail="Token invalido")
    return token
