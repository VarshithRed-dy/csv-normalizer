from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="CSV Normalization & Processing Service",
    description="API for cleaning and validating large CSV datasets",
    version="1.0.0"
)

app.include_router(router)
