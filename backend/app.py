from fastapi import FastAPI
from routes.scan import router as scan_router

app = FastAPI()
app.include_router(scan_router, prefix="/scan", tags=["scan"])


@app.get("/")
def root():
    return {"message": "Welcome to the TCG Card Scanner API!"}
