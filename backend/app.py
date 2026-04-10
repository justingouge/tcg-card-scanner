from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.scan import router as scan_router

app = FastAPI(title="TCG Card Scanner API", description="API for scanning and identifying trading card game cards from images.", version="1.0.0")
app.include_router(scan_router, tags=["scan"])

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Welcome to the TCG Card Scanner API! Use POST /scan to upload an image."}
