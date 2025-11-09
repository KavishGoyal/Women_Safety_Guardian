from fastapi import FastAPI, UploadFile, File, Depends, HTTPException, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict
import base64
import asyncio
from database import init_db, get_db, UserProfile, IncidentReport
from langraph_workflow import create_safety_workflow
from agents import AgentState
from langchain_core.messages import HumanMessage
from mcp_integration import mcp_client
from datetime import datetime

app = FastAPI(title="Women's Safety Guardian API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models
class AlertRequest(BaseModel):
    user_id: str
    location: Dict[str, float]
    message: Optional[str] = None
    threat_level: Optional[str] = "UNKNOWN"

class UserProfileCreate(BaseModel):
    user_id: str
    name: str
    phone: str
    emergency_contacts: List[Dict[str, str]]

class RouteRequest(BaseModel):
    user_id: str
    start_location: Dict[str, float]
    end_location: Dict[str, float]

# Startup
@app.on_event("startup")
async def startup():
    init_db()

# Endpoints
@app.post("/api/alert")
async def create_alert(request: AlertRequest, db = Depends(get_db)):
    """Create safety alert and trigger agent workflow"""
    
    # Create workflow
    workflow = create_safety_workflow(db)
    
    # Initialize state
    initial_state = AgentState(
        messages=[HumanMessage(content=request.message or "Emergency alert triggered")],
        current_agent="",
        user_id=request.user_id,
        location=request.location,
        threat_level=request.threat_level,
        incident_data={},
        audio_analysis={},
        image_analysis={},
        route_data={},
        emergency_triggered=False,
        next_action=""
    )
    
    # Run workflow
    result = await workflow.ainvoke(initial_state)
    
    return {
        "status": "processed",
        "threat_level": result["threat_level"],
        "emergency_triggered": result["emergency_triggered"],
        "messages": [msg.content for msg in result["messages"]],
        "current_agent": result["current_agent"]
    }

@app.post("/api/analyze/audio")
async def analyze_audio(
    user_id: str,
    location: str,
    audio: UploadFile = File(...),
    db = Depends(get_db)
):
    """Analyze audio for distress signals"""
    
    audio_data = await audio.read()
    
    # Analyze via MCP
    analysis = await mcp_client.analyze_audio(audio_data)
    
    # If distress detected, trigger workflow
    if analysis.get("distress_detected"):
        location_dict = eval(location)  # Parse location string
        
        workflow = create_safety_workflow(db)
        initial_state = AgentState(
            messages=[HumanMessage(content="Audio distress signal detected")],
            current_agent="",
            user_id=user_id,
            location=location_dict,
            threat_level="HIGH",
            incident_data={},
            audio_analysis=analysis,
            image_analysis={},
            route_data={},
            emergency_triggered=True,
            next_action=""
        )
        
        result = await workflow.ainvoke(initial_state)
        
        return {
            "status": "emergency_triggered",
            "analysis": analysis,
            "response": result
        }
    
    return {
        "status": "analyzed",
        "analysis": analysis
    }

@app.post("/api/analyze/image")
async def analyze_image(
    user_id: str,
    location: str,
    image: UploadFile = File(...),
    db = Depends(get_db)
):
    """Analyze image for threats"""
    
    image_data = await image.read()
    
    # Analyze via MCP
    analysis = await mcp_client.analyze_image(image_data)
    
    # If threats detected, trigger workflow
    if analysis.get("threats_detected"):
        location_dict = eval(location)
        
        workflow = create_safety_workflow(db)
        initial_state = AgentState(
            messages=[HumanMessage(content="Visual threats detected")],
            current_agent="",
            user_id=user_id,
            location=location_dict,
            threat_level="MEDIUM",
            incident_data={},
            audio_analysis={},
            image_analysis=analysis,
            route_data={},
            emergency_triggered=False,
            next_action=""
        )
        
        result = await workflow.ainvoke(initial_state)
        
        return {
            "status": "threats_analyzed",
            "analysis": analysis,
            "response": result
        }
    
    return {
        "status": "analyzed",
        "analysis": analysis
    }

@app.post("/api/route/evaluate")
async def evaluate_route(request: RouteRequest, db = Depends(get_db)):
    """Evaluate route safety"""
    
    workflow = create_safety_workflow(db)
    
    initial_state = AgentState(
        messages=[HumanMessage(content="Evaluate route safety")],
        current_agent="",
        user_id=request.user_id,
        location=request.start_location,
        threat_level="NONE",
        incident_data={},
        audio_analysis={},
        image_analysis={},
        route_data={"destination": request.end_location},
        emergency_triggered=False,
        next_action="route_safety"
    )
    
    result = await workflow.ainvoke(initial_state)
    
    return {
        "status": "evaluated",
        "route_data": result["route_data"],
        "recommendations": [msg.content for msg in result["messages"]]
    }

@app.post("/api/user/profile")
async def create_user_profile(profile: UserProfileCreate, db = Depends(get_db)):
    """Create user profile"""
    
    user = UserProfile(
        user_id=profile.user_id,
        name=profile.name,
        phone=profile.phone,
        emergency_contacts=profile.emergency_contacts
    )
    db.add(user)
    db.commit()
    
    return {"status": "created", "user_id": profile.user_id}

@app.get("/api/incidents/{user_id}")
async def get_user_incidents(user_id: str, db = Depends(get_db)):
    """Get user incident history"""
    
    incidents = db.query(IncidentReport).filter_by(user_id=user_id).order_by(
        IncidentReport.timestamp.desc()
    ).limit(10).all()
    
    return {
        "incidents": [
            {
                "id": inc.id,
                "timestamp": inc.timestamp.isoformat(),
                "threat_level": inc.threat_level,
                "location": {"lat": inc.location_lat, "lon": inc.location_lon},
                "status": inc.status
            }
            for inc in incidents
        ]
    }

@app.websocket("/ws/live")
async def websocket_live_monitoring(websocket: WebSocket, db = Depends(get_db)):
    """WebSocket for live monitoring"""
    await websocket.accept()
    
    try:
        while True:
            data = await websocket.receive_json()
            
            # Process based on type
            if data["type"] == "location_update":
                # Check location safety
                safety = await mcp_client.get_location_safety_score(
                    data["location"]["lat"],
                    data["location"]["lon"]
                )
                await websocket.send_json({
                    "type": "safety_update",
                    "safety_score": safety["safety_score"]
                })
            
            elif data["type"] == "sos":
                # Trigger emergency workflow
                workflow = create_safety_workflow(db)
                initial_state = AgentState(
                    messages=[HumanMessage(content="SOS button pressed")],
                    current_agent="",
                    user_id=data["user_id"],
                    location=data["location"],
                    threat_level="CRITICAL",
                    incident_data={},
                    audio_analysis={},
                    image_analysis={},
                    route_data={},
                    emergency_triggered=True,
                    next_action=""
                )
                
                result = await workflow.ainvoke(initial_state)
                
                await websocket.send_json({
                    "type": "emergency_response",
                    "status": "help_on_way",
                    "messages": [msg.content for msg in result["messages"]]
                })
    
    except Exception as e:
        print(f"WebSocket error: {e}")
    finally:
        await websocket.close()

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}