from fastapi import FastAPI
from sqlmodel import SQLModel
from db import engine
from auth import auth_router
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

app = FastAPI()

app.include_router(auth_router, prefix="/auth", tags=["auth"])

@app.on_event("startup")
def on_startup():
    create_db_and_tables()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)