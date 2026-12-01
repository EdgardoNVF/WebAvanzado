from fastapi import APIRouter, HTTPException, Response
from application.use_cases_user import UseCaseUser
from domain.database import get_connection
from domain.entities import UserCreate, UserResponse
from psycopg.errors import UniqueViolation

#http://ip:port/api/users
router=APIRouter(
    prefix="/api/users",
    tags=["Users"]
)


#insert
@router.post("", response_model=UserResponse, status_code=201)
def create_user(user:UserCreate):
    try:
        with get_connection() as conn:
            use_case=UseCaseUser(conn)
            return use_case.insert(user)
    except UniqueViolation:
        raise HTTPException(
            status_code=400,
            detail="el correo ya existe!!!"
        )
    

@router.get("",response_model=list[UserResponse], status_code=200)
def get_users():
    with get_connection() as conn:
        use_case=UseCaseUser(conn)
        return use_case.get_users()

#http://ip:port/api/users/4
@router.delete("/{id}", status_code=204)
def delete_user(id:int):
    with get_connection() as conn:
        use_case=UseCaseUser(conn)
        
        if use_case.delete_user(id)==0:
            raise HTTPException(
                status_code=404,
                detail="el usuario no existe"
            )
        return Response(status_code=204)
            
    