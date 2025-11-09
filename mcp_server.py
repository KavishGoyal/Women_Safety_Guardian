from fastapi import FastAPI, UploadFile, File
import random

mcp_app = FastAPI(title="MCP Server")

@mcp_app.post("/emergency/alert")
async def emergency_alert(data: dict):
    """Mock emergency service alert"""
    return {
        "status": "success",
        "alert_id": f"ALERT_{random.randint(1000, 9999)}",
        "message": "Emergency services notified",
        "estimated_arrival": "5-10 minutes"
    }

@mcp_app.get("/location/safety")
async def location_safety(lat: float, lon: float):
    """Mock location safety score"""
    # Simple scoring based on time of day
    from datetime import datetime
    hour = datetime.now().hour
    
    # Lower safety score at night
    if 22 <= hour or hour <= 5:
        base_score = 0.4
    elif 6 <= hour <= 9 or 17 <= hour <= 21:
        base_score = 0.6
    else:
        base_score = 0.8
    
    # Add randomness
    safety_score = base_score + random.uniform(-0.1, 0.1)
    safety_score = max(0.0, min(1.0, safety_score))
    
    return {
        "safety_score": safety_score,
        "factors": {
            "lighting": "good" if hour < 22 and hour > 6 else "poor",
            "crowd_density": "high" if 9 <= hour <= 21 else "low",
            "crime_rate": "low"
        }
    }

@mcp_app.post("/sms/send")
async def send_sms(data: dict):
    """Mock SMS sending"""
    return {
        "status": "sent",
        "message_id": f"SMS_{random.randint(10000, 99999)}",
        "recipient": data.get("phone")
    }

@mcp_app.post("/audio/analyze")
async def analyze_audio(audio: UploadFile = File(...)):
    """Mock audio analysis"""
    # Simulate analysis
    distress_keywords = ["help", "stop", "no", "emergency"]
    
    return {
        "distress_detected": random.random() < 0.3,  # 30% chance for demo
        "confidence": random.uniform(0.6, 0.95),
        "keywords": random.sample(distress_keywords, k=random.randint(0, 2)),
        "audio_quality": "good"
    }

@mcp_app.post("/vision/analyze")
async def analyze_image(image: UploadFile = File(...)):
    """Mock image analysis"""
    possible_threats = [
        "Person following detected",
        "Dark isolated area",
        "Multiple people approaching",
        "Suspicious vehicle nearby"
    ]
    
    has_threats = random.random() < 0.25  # 25% chance for demo
    
    return {
        "threats_detected": random.sample(possible_threats, k=random.randint(1, 2)) if has_threats else [],
        "confidence": random.uniform(0.7, 0.95),
        "objects_detected": ["person", "vehicle", "building"],
        "lighting_condition": "adequate"
    }

@mcp_app.get("/location/safe_places")
async def get_safe_places(lat: float, lon: float, radius: int = 2000):
    """Mock safe places"""
    safe_places = [
        {"name": "City Police Station", "type": "police", "distance": 450},
        {"name": "General Hospital", "type": "hospital", "distance": 680},
        {"name": "Central Mall", "type": "public_area", "distance": 320},
        {"name": "Metro Station", "type": "transport", "distance": 550},
        {"name": "24/7 Pharmacy", "type": "pharmacy", "distance": 280}
    ]
    
    return {"places": safe_places}

@mcp_app.get("/health")
async def health():
    return {"status": "healthy", "service": "MCP Server"}