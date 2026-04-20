from fastapi import FastAPI
from app.demos.saas.features.auth.interfaces.routers.auth_router import router as auth_router

app = FastAPI(title="SaaS Demo API")

app.include_router(auth_router, prefix="/api/saas/auth", tags=["Auth"])

@app.get("/")
def root():
    return {"message": "API running 🚀"}