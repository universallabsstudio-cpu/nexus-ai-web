from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1 import handwriting
import uvicorn

app = FastAPI(
    title="Nexus AI Handwriting Studio",
    description="Backend API for OCR and Handwriting Generation",
    version="1.0.0"
)

# Website ko backend se connect karne ke liye
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Routes
app.include_router(handwriting.router, prefix="/api/v1/handwriting", tags=["Handwriting & OCR"])

@app.get("/")
def read_root():
    return {"status": "Nexus Online", "admin": "Admin", "system": "Ready for operations"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)