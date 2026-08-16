from fastapi import FastAPI
from src.routers.student import router

app = FastAPI()
app.include_router(router)