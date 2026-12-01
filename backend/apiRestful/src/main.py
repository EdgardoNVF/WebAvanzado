from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from infraestructure.api import router

app = FastAPI(
    title="Users API",
    version="1.0.0"
)

#añadimos CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"]
)

#añadimos las rutas
app.include_router(router)