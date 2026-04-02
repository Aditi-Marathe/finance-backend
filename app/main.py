from fastapi import FastAPI
from app.database import Base, engine
from app.routes import user_routes, record_routes, summary_routes

app = FastAPI()
@app.get("/")
def home():
    return {"message": "Finance API is running 🚀"}

Base.metadata.create_all(bind=engine)

app.include_router(user_routes.router)
app.include_router(record_routes.router)
app.include_router(summary_routes.router)