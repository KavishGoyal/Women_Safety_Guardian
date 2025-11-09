from typing import TypedDict, Annotated, Sequence, Dict, Any
from langchain_groq import ChatGroq
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langgraph.graph import StateGraph, END
# from langgraph.prebuilt import ToolExecutor
import operator
from datetime import datetime
from config import config
from database import SafetyRoute, UserProfile, IncidentReport


# Initialize Groq LLM
llm = ChatGroq(
    groq_api_key=config.GROQ_API_KEY,
    model_name=config.GROQ_MODEL,
    temperature=config.TEMPERATURE
)

# Agent State
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    current_agent: str
    user_id: str
    location: Dict[str, float]
    threat_level: str
    incident_data: Dict[str, Any]
    audio_analysis: Dict[str, Any]
    image_analysis: Dict[str, Any]
    route_data: Dict[str, Any]
    emergency_triggered: bool
    next_action: str

# ============================================================================
# AGENT 1: Threat Detection Agent
# ============================================================================

class ThreatDetectionAgent:
    """Analyzes multimodal inputs for threats"""
    
    def __init__(self, llm, mcp_client):
        self.llm = llm
        self.mcp_client = mcp_client
        self.name = "ThreatDetectionAgent"
    
    async def analyze(self, state: AgentState) -> AgentState:
        """Analyze all inputs for potential threats"""
        
        # Get latest message
        last_message = state["messages"][-1] if state["messages"] else None
        
        # Analyze audio if present
        audio_threats = []
        if state.get("audio_analysis"):
            audio_data = state["audio_analysis"]
            if audio_data.get("distress_detected"):
                audio_threats.append("Distress signals detected in audio")
            if audio_data.get("keywords", []):
                audio_threats.append(f"Alert keywords: {', '.join(audio_data['keywords'])}")
        
        # Analyze image if present
        visual_threats = []
        if state.get("image_analysis"):
            image_data = state["image_analysis"]
            threats = image_data.get("threats_detected", [])
            visual_threats.extend(threats)
        
        # Analyze text/context
        context = f"""
        User Location: {state.get('location', {})}
        Audio Threats: {audio_threats}
        Visual Threats: {visual_threats}
        User Message: {last_message.content if last_message else "None"}
        Time: {datetime.now().strftime('%H:%M')}
        """
        
        prompt = f"""You are a Threat Detection AI for women's safety. Analyze the following situation:

{context}

Assess the threat level (NONE, LOW, MEDIUM, HIGH, CRITICAL) and provide:
1. Threat level assessment
2. Specific threats identified
3. Recommended immediate actions
4. Whether emergency services should be contacted

Be cautious and prioritize safety. Format response as JSON."""

        response = await self.llm.ainvoke([HumanMessage(content=prompt)])
        
        # Parse threat level
        content = response.content.lower()
        if "critical" in content or "emergency" in content:
            threat_level = "CRITICAL"
            emergency_triggered = True
        elif "high" in content:
            threat_level = "HIGH"
            emergency_triggered = True
        elif "medium" in content:
            threat_level = "MEDIUM"
            emergency_triggered = False
        elif "low" in content:
            threat_level = "LOW"
            emergency_triggered = False
        else:
            threat_level = "NONE"
            emergency_triggered = False
        
        state["threat_level"] = threat_level
        state["emergency_triggered"] = emergency_triggered
        state["incident_data"] = {
            "audio_threats": audio_threats,
            "visual_threats": visual_threats,
            "analysis": response.content,
            "timestamp": datetime.now().isoformat()
        }
        state["messages"].append(AIMessage(content=f"[{self.name}] {response.content}"))
        state["current_agent"] = self.name
        
        # Determine next agent
        if emergency_triggered:
            state["next_action"] = "emergency_coordinator"
        else:
            state["next_action"] = "route_safety"
        
        return state

# ============================================================================
# AGENT 2: Emergency Coordinator Agent
# ============================================================================

class EmergencyCoordinatorAgent:
    """Coordinates emergency response"""
    
    def __init__(self, llm, mcp_client, db):
        self.llm = llm
        self.mcp_client = mcp_client
        self.db = db
        self.name = "EmergencyCoordinatorAgent"
    
    async def coordinate(self, state: AgentState) -> AgentState:
        """Coordinate emergency response"""
        
        user_id = state.get("user_id")
        location = state.get("location", {})
        threat_level = state.get("threat_level", "UNKNOWN")
        
        actions_taken = []
        
        # Get user profile for emergency contacts
        user_profile = self.db.query(UserProfile).filter_by(user_id=user_id).first()
        
        if state.get("emergency_triggered") or threat_level in ["CRITICAL", "HIGH"]:
            # Alert emergency services via MCP
            incident_data = {
                "user_id": user_id,
                "location": location,
                "threat_level": threat_level,
                "timestamp": datetime.now().isoformat(),
                "details": state.get("incident_data", {})
            }
            
            mcp_response = await self.mcp_client.call_emergency_service(incident_data)
            actions_taken.append(f"Emergency services notified: {mcp_response.get('status')}")
            
            # Alert emergency contacts
            if user_profile and user_profile.emergency_contacts:
                for contact in user_profile.emergency_contacts:
                    message = f"EMERGENCY ALERT: {user_profile.name} may be in danger. Location: {location}. Please check on them immediately."
                    sms_response = await self.mcp_client.send_sms_alert(
                        contact.get("phone"), 
                        message
                    )
                    actions_taken.append(f"Alert sent to {contact.get('name')}")
            
            # Save incident to database
            incident = IncidentReport(
                user_id=user_id,
                location_lat=location.get("lat"),
                location_lon=location.get("lon"),
                incident_type="threat_detected",
                threat_level=threat_level,
                description=str(state.get("incident_data")),
                emergency_triggered=True
            )
            self.db.add(incident)
            self.db.commit()
            actions_taken.append("Incident logged in database")
        
        # Generate response
        prompt = f"""You are an Emergency Coordinator AI. A {threat_level} threat has been detected.

Actions taken:
{chr(10).join('- ' + action for action in actions_taken)}

Provide clear, calm instructions to the user on:
1. Immediate safety steps
2. What to expect (police/help arrival)
3. How to stay safe until help arrives
4. Reassurance

Be direct, empathetic, and action-oriented."""

        response = await self.llm.ainvoke([HumanMessage(content=prompt)])
        
        state["messages"].append(AIMessage(content=f"[{self.name}] {response.content}"))
        state["current_agent"] = self.name
        state["next_action"] = "support"
        
        return state

# ============================================================================
# AGENT 3: Route Safety Agent
# ============================================================================

class RouteSafetyAgent:
    """Evaluates and suggests safe routes"""
    
    def __init__(self, llm, mcp_client, db):
        self.llm = llm
        self.mcp_client = mcp_client
        self.db = db
        self.name = "RouteSafetyAgent"
    
    async def evaluate_route(self, state: AgentState) -> AgentState:
        """Evaluate route safety"""
        
        location = state.get("location", {})
        lat = location.get("lat", 0)
        lon = location.get("lon", 0)
        
        # Get location safety score via MCP
        safety_data = await self.mcp_client.get_location_safety_score(lat, lon)
        safety_score = safety_data.get("safety_score", 0.5)
        
        # Get nearby safe places
        safe_places = await self.mcp_client.get_nearest_safe_places(lat, lon)
        
        # Analyze with LLM
        prompt = f"""You are a Route Safety AI for women's safety.

Current Location Safety Score: {safety_score}/1.0
Nearby Safe Places: {safe_places[:3]}
Current Time: {datetime.now().strftime('%H:%M')}
Threat Level: {state.get('threat_level', 'NONE')}

Provide:
1. Safety assessment of current location
2. List of 3 nearest safe places (police stations, hospitals, public areas)
3. Route recommendations
4. Safety tips for traveling

Be specific and actionable."""

        response = await self.llm.ainvoke([HumanMessage(content=prompt)])
        
        # Save route data
        route_record = SafetyRoute(
            user_id=state.get("user_id"),
            start_lat=lat,
            start_lon=lon,
            route_data={"safe_places": safe_places},
            safety_score=safety_score
        )
        self.db.add(route_record)
        self.db.commit()
        
        state["route_data"] = {
            "safety_score": safety_score,
            "safe_places": safe_places,
            "recommendations": response.content
        }
        state["messages"].append(AIMessage(content=f"[{self.name}] {response.content}"))
        state["current_agent"] = self.name
        state["next_action"] = "support"
        
        return state

# ============================================================================
# AGENT 4: Support Agent
# ============================================================================

class SupportAgent:
    """Provides emotional support and guidance"""
    
    def __init__(self, llm):
        self.llm = llm
        self.name = "SupportAgent"
    
    async def support(self, state: AgentState) -> AgentState:
        """Provide support and guidance"""
        
        threat_level = state.get("threat_level", "NONE")
        
        # Get conversation history
        recent_messages = state["messages"][-5:] if len(state["messages"]) > 5 else state["messages"]
        context = "\n".join([f"{msg.__class__.__name__}: {msg.content}" for msg in recent_messages])
        
        prompt = f"""You are a compassionate Support AI for women's safety.

Situation:
- Threat Level: {threat_level}
- Emergency Triggered: {state.get('emergency_triggered', False)}

Recent conversation:
{context}

Provide:
1. Empathetic acknowledgment of their situation
2. Calm reassurance
3. Practical next steps
4. Reminder of available resources
5. Check-in question

Be warm, professional, and empowering. Focus on their agency and safety."""

        response = await self.llm.ainvoke([HumanMessage(content=prompt)])
        
        state["messages"].append(AIMessage(content=f"[{self.name}] {response.content}"))
        state["current_agent"] = self.name
        state["next_action"] = "end"
        
        return state