"""
Configuration de l'application
"""
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    """Configuration de l'application"""
    
    # Database
    DATABASE_URL: str = "sqlite:///./positioning_builder.db"
    
    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = True
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Upload
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_EXTENSIONS: List[str] = ["jpg", "jpeg", "png", "gif", "webp"]
    UPLOAD_DIR: str = "uploads"
    
    # Paths
    POSITIONING_IMAGES_DIR: str = "uploads/positioning"
    REFERENCE_IMAGES_DIR: str = "uploads/reference"
    TEMP_DIR: str = "uploads/temp"
    PROJECTS_DIR: str = "data/projects"
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()