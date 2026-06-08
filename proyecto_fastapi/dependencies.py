from fastapi import HTTPException, Query 
from typing_extensions import Annotated

def verify_api_token(token: Annotated[str, Query()]):
    if token != "nivel-intermedio-2026":
        raise HTTPException(status_code=401, detail="Token invalido")
    return token
