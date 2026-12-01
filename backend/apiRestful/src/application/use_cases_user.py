from psycopg import Connection
from psycopg.rows import DictRow
from domain.entities import UserCreate, UserResponse


class UseCaseUser:
    
    def __init__(self, connection:Connection[DictRow]):
        self.__connection=connection
    
    
    def insert(self, user:UserCreate):
        with self.__connection.cursor() as cursor:
            
            cursor.execute(
                """
                INSERT INTO users (name, email, surname, address)
                VALUES (%s, %s, %s, %s)
                RETURNING *
                """,
                (
                  user.name,
                  user.email,
                  user.surname,
                  user.address
                )
            )
            return UserResponse.model_validate(cursor.fetchone())
        
    
    def get_users(self):
        with self.__connection.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM users ORDER BY id"
            )
                
            return [UserResponse.model_validate(t) for t in cursor.fetchall()]
        
    def delete_user(self, id:int):
        with self.__connection.cursor() as cursor:
            cursor.execute(
                "DELETE FROM users WHERE id = %s",
                (id,)
            )
            return cursor.rowcount
            

