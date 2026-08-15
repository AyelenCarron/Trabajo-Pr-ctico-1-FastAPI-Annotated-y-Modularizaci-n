from fastapi import FastAPI, Depends
from app.productos.dependencies import verify_api_token #importamos la función de verificación del token desde el archivo dependencies.py
from app.usuarios import router as usuarios_router #importamos el router de usuarios desde el archivo usuarios.py
from app.productos import router as productos_router #importamos el router de productos desde el archivo productos.py


app = FastAPI() #creamos una instancia de FastAPI para nuestra aplicación

app.include_router(usuarios_router.router) #incluimos el router de usuarios sin dependencias
app.include_router(productos_router.router, dependencies=[Depends(verify_api_token)]) #incluimos el router de productos con la dependencia de verificación del token, lo que significa que todos los endpoints dentro de este router requerirán un token válido para acceder

@app.get("/") #definimos un endpoint raíz para verificar que la API está funcionando correctamente
async def root():
    return {"mensaje": "Bienvenido a la API de FastAPI con autenticación global"}#  respondemos con un mensaje de bienvenida para confirmar que la API está funcionando correctamenteS