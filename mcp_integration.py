import httpx
from typing import Dict, Any, List
import json
import os

MCP_SERVER_URL: str = os.getenv("MCP_SERVER_URL", "http://localhost:8001")

class MCPClient:
    """Model Context Protocol integration for external services"""
    
    def __init__(self, server_url: str):
        self.server_url = server_url
        self.client = httpx.AsyncClient(timeout=30.0)
    
    async def call_emergency_service(self, incident_data: Dict[str, Any]) -> Dict[str, Any]:
        """Call emergency services via MCP"""
        try:
            response = await self.client.post(
                f"{self.server_url}/emergency/alert",
                json={
                    "type": "emergency_alert",
                    "data": incident_data,
                    "priority": "critical"
                }
            )
            return response.json()
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    async def get_location_safety_score(self, lat: float, lon: float) -> Dict[str, Any]:
        """Get safety score for location"""
        try:
            response = await self.client.get(
                f"{self.server_url}/location/safety",
                params={"lat": lat, "lon": lon}
            )
            return response.json()
        except Exception as e:
            return {"safety_score": 0.5, "error": str(e)}
    
    async def send_sms_alert(self, phone: str, message: str) -> Dict[str, Any]:
        """Send SMS alert via MCP"""
        try:
            response = await self.client.post(
                f"{self.server_url}/sms/send",
                json={"phone": phone, "message": message}
            )
            return response.json()
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    async def analyze_audio(self, audio_data: bytes) -> Dict[str, Any]:
        """Analyze audio for distress signals"""
        try:
            response = await self.client.post(
                f"{self.server_url}/audio/analyze",
                files={"audio": audio_data}
            )
            return response.json()
        except Exception as e:
            return {"distress_detected": False, "error": str(e)}
    
    async def analyze_image(self, image_data: bytes) -> Dict[str, Any]:
        """Analyze image for threats"""
        try:
            response = await self.client.post(
                f"{self.server_url}/vision/analyze",
                files={"image": image_data}
            )
            return response.json()
        except Exception as e:
            return {"threats_detected": [], "error": str(e)}
    
    async def get_nearest_safe_places(self, lat: float, lon: float) -> List[Dict[str, Any]]:
        """Get nearest safe places"""
        try:
            response = await self.client.get(
                f"{self.server_url}/location/safe_places",
                params={"lat": lat, "lon": lon, "radius": 2000}
            )
            return response.json().get("places", [])
        except Exception as e:
            return []

mcp_client = MCPClient(MCP_SERVER_URL)