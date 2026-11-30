from fastapi import FastAPI
from routes import router

app=FastAPI(
    title="Class API",
    version="1.0.0"
)

app.include_router(router)