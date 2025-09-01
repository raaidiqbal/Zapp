from fastapi import FastAPI
from app.api.routes import router
from app.db.base import Base
from app.db.session import engine
from app.db.models import item  # ensure models are imported

def create_app():
    Base.metadata.create_all(bind=engine)

    app = FastAPI()
    app.include_router(router)

    @app.get("/")
    def root():
        return {"message": "Zapp backend is running"}

    return app
