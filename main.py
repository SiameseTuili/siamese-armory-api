
from fastapi import FastAPI

app = FastAPI(
    title="Siamese Armory API",
    description="World of Warcraft Mists of Pandaria Classic",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "name": "Siamese Armory API",
        "status": "online",
        "version": "1.0.0"
    }

@app.get("/api/health")
def health():
    return {
        "status": "healthy",
        "service": "Siamese Armory"
    }
  
