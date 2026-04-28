from fastapi import FastAPI
from app.routes import chat
from app.routes import upload
from app.db.database import engine
from app.db.models import Base
from app.routes import auth

Base.metadata.create_all(bind=engine)


app = FastAPI()
app.include_router(auth.router)
app.include_router(upload.router)
app.include_router(chat.router)
Base.metadata.create_all(bind=engine)

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "AI Study Coach Backend Running"}