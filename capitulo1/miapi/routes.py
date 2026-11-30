from fastapi import APIRouter
from data import usuarios, armas

#http://ip:port/api/data
router=APIRouter(
    prefix="/api/data",
    tags=["information"]
)

'''
Rutas:
    http Methods:
        - GET -> consultar
        - POST -> insertar
        - PUT -> actualizar
        - DELETE -> eliminar
'''

#http://ip:port/api/data/users
@router.get("/users", status_code=200)
def get_users():
    lista=[]
    for t in usuarios:
        lista.append({"user":t})
    
    return lista

