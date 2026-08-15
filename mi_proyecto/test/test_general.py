import pytest 
from fastapi.testclient import TestClient
from app.main import app
from app.database import db_productos, db_usuarios


client = TestClient(app)

def test_registro_usuario_exitoso(): #Test 1.1 (Registro Exitoso)

    db_usuarios.clear()
    
    payload = {
        "username": "Lucas",
        "edad": 27
    }
    response = client.post("/users/", json=payload)
    assert response.status_code == 201
    assert response.json()["mensaje"] == "Usuario registrado exitosamente"
    
    
    
def test_crear_usaurio_esquema_invalido(): #Test 1.2 (Fallo de Validación en Esquema):

    db_usuarios.clear()
    
    payload = {
        "username": "Lucas",
        "edad": -5  # Edad inválida
    }
    response = client.post("/users/", json=payload)
    assert response.status_code == 422
    assert "detail" in response.json()
    
def test_crear_usuario_duplicado(): #Test 1.3 (Control de Duplicados)

    db_usuarios.clear()
    

    payload = {
        "username": "Lucas",
        "edad": 27
    }
    client.post("/users/", json=payload)
    

    response = client.post("/users/", json=payload)
    assert response.status_code == 400
    assert response.json()["detail"] == "El usuario ya está registrado"
    
    
def test_buscar_usuario_por_id_y_parametros(): #Test 1.4 (Búsqueda por ID y Parámetros)
    db_usuarios.clear()
    
    payload = {
        "username": "Lucas",
        "edad": 27
    }
    response =  client.post("/users/", json=payload)
    user_id = response.json()["usuario"]["id"]


    response = client.get(f"/users/{user_id}")
    
    
    assert response.status_code == 200
    assert response.json() ["username"] == "Lucas"
    assert response.json() ["edad"] == 27
    
    response = client.get(f"/users/{user_id}?busqueda=general")  
    assert response.status_code == 200
    datos = response.json()
    assert datos.get("usuario")["username"] == "Lucas"
    assert datos.get("usuario")["edad"] == 27
    assert datos.get("usuario")["id"] == user_id    
    assert datos.get("busqueda") == "general"


def test_buscar_id_no_existente(): #Test 1.4.2 ( ID no existe )

    db_usuarios.clear()
    
    response = client.get(f"/users/{22}")
    assert response.status_code == 404
    assert response.json()["detail"] == "Usuario no encontrado"
    
    
    response = client.get(f"/users/{0}")
    assert response.status_code == 422
    assert "detail" in response.json()
    
    
def test_crear_producto_token_valido():   #Test 2.1 (Acceso Concedido - Token Correcto)

    db_productos.clear()
    
    payload = {
        "nombre": "Chevrolet_Onix",
        "precio": 31000000.01
    }
    response = client.post("/products/?token=nivel-intermedio-2026", json=payload)
    assert response.status_code == 201
    assert response.json()["mensaje"] == "Producto 'Chevrolet_Onix' con precio 31000000.01 agregado exitosamente."
    

def test_crear_producto_token_invalido():  # Test 2.2 (Acceso Denegado - Token Incorrecto)

    db_productos.clear()
    
    payload = {
        "nombre": "Chevrolet_Onix",
        "precio": 31000000.01
    }
    response = client.post("/products/?token=token-invalido", json=payload)
    assert response.status_code == 401
    assert response.json()["detail"] == "Token de autenticación es inválido"
    
    
def test_proteccion_por_enrutador():  ## Test 3.1 (Protección por Enrutador)#
    response = client.get("/products/list")
    assert response.status_code == 401
    assert response.json()["detail"] == "Token de autenticación es inválido"
