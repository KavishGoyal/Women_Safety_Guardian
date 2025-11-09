from agents import ThreatDetectionAgent, EmergencyCoordinatorAgent, RouteSafetyAgent, SupportAgent
from langgraph.graph import StateGraph, END
from mcp_integration import mcp_client
from agents import llm, AgentState

def create_safety_workflow(db):
    """Create LangGraph workflow for multi-agent coordination"""
    
    # Initialize agents
    threat_agent = ThreatDetectionAgent(llm, mcp_client)
    emergency_agent = EmergencyCoordinatorAgent(llm, mcp_client, db)
    route_agent = RouteSafetyAgent(llm, mcp_client, db)
    support_agent = SupportAgent(llm)
    
    # Create graph
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("threat_detection", threat_agent.analyze)
    workflow.add_node("emergency_coordinator", emergency_agent.coordinate)
    workflow.add_node("route_safety", route_agent.evaluate_route)
    workflow.add_node("support", support_agent.support)
    
    # Define routing logic
    def route_after_threat(state: AgentState) -> str:
        return state.get("next_action", "route_safety")
    
    def route_after_emergency(state: AgentState) -> str:
        return state.get("next_action", "support")
    
    def route_after_route(state: AgentState) -> str:
        return state.get("next_action", "support")
    
    # Set entry point
    workflow.set_entry_point("threat_detection")
    
    # Add conditional edges
    workflow.add_conditional_edges(
        "threat_detection",
        route_after_threat,
        {
            "emergency_coordinator": "emergency_coordinator",
            "route_safety": "route_safety"
        }
    )
    
    workflow.add_conditional_edges(
        "emergency_coordinator",
        route_after_emergency,
        {"support": "support"}
    )
    
    workflow.add_conditional_edges(
        "route_safety",
        route_after_route,
        {"support": "support"}
    )
    
    workflow.add_edge("support", END)
    
    return workflow.compile()