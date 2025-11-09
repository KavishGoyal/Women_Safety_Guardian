from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, JSON, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os
from config import config

Base = declarative_base()

class IncidentReport(Base):
    __tablename__ = "incident_reports"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    location_lat = Column(Float)
    location_lon = Column(Float)
    incident_type = Column(String)
    threat_level = Column(String)
    description = Column(Text)
    audio_analysis = Column(JSON)
    image_analysis = Column(JSON)
    status = Column(String, default="active")
    emergency_triggered = Column(Boolean, default=False)

class SafetyRoute(Base):
    __tablename__ = "safety_routes"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    start_lat = Column(Float)
    start_lon = Column(Float)
    end_lat = Column(Float)
    end_lon = Column(Float)
    route_data = Column(JSON)
    safety_score = Column(Float)
    warnings = Column(JSON)

class UserProfile(Base):
    __tablename__ = "user_profiles"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(String, unique=True, nullable=False)
    name = Column(String)
    phone = Column(String)
    emergency_contacts = Column(JSON)
    preferences = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)

class AgentLog(Base):
    __tablename__ = "agent_logs"
    
    id = Column(Integer, primary_key=True)
    agent_name = Column(String)
    action = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)
    details = Column(JSON)

# DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://postgres:root@localhost:5432/women_safety_db")
# Database setup
engine = create_engine(config.DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()