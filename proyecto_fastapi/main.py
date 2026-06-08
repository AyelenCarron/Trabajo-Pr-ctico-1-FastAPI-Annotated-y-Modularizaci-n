from fastapi import FastAPI, Depends
from routers import usuarios, productos 
from fastapi.middleware.cors import CORSMiddleware
from dependencies import verify_api_token


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(usuarios.router)
app.include_router(productos.router, dependencies=[Depends(verify_api_token)])



@app.get("/")
async def root():
    return {"message": "Bienvenido a la API de FastAPI con autenticación global"}