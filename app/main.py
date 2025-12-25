from fastapi import FastAPI
from app.api.v1.routes import test

app = FastAPI()

@app.get('/health', tags=["Health"])
async def health_check():
    return {"status":"healthy"}

app.include_router(test.router, prefix="/api/v1")