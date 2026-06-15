from fastapi import FastAPI, Depends
from routers import usuarios, productos #importamos las rutas que contienen los endpoits de usuarios y productos
from dependencies import verify_api_token #importamos la función de verificación del token desde el archivo dependencies.py

app = FastAPI() #creamos una instancia de FastAPI para nuestra aplicación

app.include_router(usuarios.router) #incluimos el router de usuarios sin dependencias
app.include_router(productos.router, dependencies=[Depends(verify_api_token)]) #incluimos el router de productos con la dependencia de verificación del token, lo que significa que todos los endpoints dentro de este router requerirán un token válido para acceder

@app.get("/") #definimos un endpoint raíz para verificar que la API está funcionando correctamente
async def root():# 
    return {"message": "Bienvenido a la API de FastAPI con autenticación global"}#  respondemos con un mensaje de bienvenida para confirmar que la API está funcionando correctamenteS