"""
Positioning Builder - FastAPI Backend
Application principale
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

# Importer les routers
from app.routes import student, builder

# Créer l'application
app = FastAPI(
    title="Positioning Builder API",
    description="API pour le système d'apprentissage du positionnement radiologique",
    version="1.0.0",
)

# Configuration CORS (pour que le frontend puisse appeler l'API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Créer les dossiers uploads s'ils n'existent pas
os.makedirs("uploads/positioning", exist_ok=True)
os.makedirs("uploads/reference", exist_ok=True)
os.makedirs("uploads/temp", exist_ok=True)

# Monter les dossiers statiques pour servir les images
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

@app.get("/")
async def root():
    """Route racine"""
    return {
        "message": "Positioning Builder API",
        "version": "1.0.0",
        "docs": "/docs",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

# Enregistrer les routers
app.include_router(student.router, prefix="/api/student", tags=["student"])
app.include_router(builder.router, prefix="/api/builder", tags=["builder"])
