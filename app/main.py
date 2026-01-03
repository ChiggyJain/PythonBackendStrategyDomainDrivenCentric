from fastapi import FastAPI
from app.domains.users.routes import router as user_router

app = FastAPI(title="Strategy2 – Domain Centric")
app.include_router(user_router, prefix="/api")