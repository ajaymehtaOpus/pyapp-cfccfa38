from fastapi import FastAPI
from src.auth import auth_router
from src.user import user_router

app = FastAPI()

app.include_router(auth_router, prefix="/api/auth")
app.include_router(user_router, prefix="/api/user")

@app.get("/api/example")
async def example():
    return {"message": "This is an example endpoint."}