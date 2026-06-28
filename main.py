from fastapi import FastAPI
from controllers.controller import router
from models.models import Base
from data import engine
Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(router)

@app.get('/')
async def home():
    return {
        "message":"Rabotaet- ura"
    }