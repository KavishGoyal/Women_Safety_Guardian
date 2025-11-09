import os
from dataclasses import dataclass
from typing import Optional
from dotenv import load_dotenv
load_dotenv()

@dataclass
class Config:
    # Database
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://postgres:root@localhost:5432/women_safety_db")
    
    # API Keys
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    
    # MCP Settings
    MCP_SERVER_URL: str = os.getenv("MCP_SERVER_URL", "http://localhost:8001")
    
    # Emergency Settings
    EMERGENCY_CONTACTS: list = None
    POLICE_API_URL: str = "https://api.example.com/police"  # Configure with real API
    
    # Model Settings
    GROQ_MODEL: str = "llama-3.3-70b-versatile"
    TEMPERATURE: float = 0.1
    
    def __post_init__(self):
        if self.EMERGENCY_CONTACTS is None:
            self.EMERGENCY_CONTACTS = []

config = Config()