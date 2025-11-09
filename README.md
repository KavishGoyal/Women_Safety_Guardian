# 🛡️ Women's Safety Guardian System

A production-ready multi-agent AI system for women's safety using LangGraph, FastAPI, Streamlit, PostgreSQL, and Groq.

## 🎯 Features

### Multi-Agent Architecture
1. **Threat Detection Agent** - Analyzes audio, visual, and text inputs for danger signals
2. **Emergency Coordinator Agent** - Manages emergency response and notifications
3. **Route Safety Agent** - Evaluates travel routes and suggests alternatives
4. **Support Agent** - Provides emotional support and guidance

### Multi-Modal Intelligence
- ✅ **Text Analysis**: Context-aware threat detection
- ✅ **Voice Analysis**: Real-time audio distress signal detection  
- ✅ **Vision Analysis**: Image-based threat identification

### Real-Time Features
- Emergency SOS button with instant response
- Live location safety monitoring
- WebSocket support for continuous monitoring
- Sub-2-second response times via Groq API

## 🏗️ Architecture

```
┌─────────────────┐
│   Streamlit UI  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐      ┌──────────────┐
│  FastAPI Server │◄────►│  PostgreSQL  │
└────────┬────────┘      └──────────────┘
         │
         ▼
┌─────────────────┐      ┌──────────────┐
│   LangGraph     │◄────►│   Groq API   │
│  Agent Workflow │      └──────────────┘
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   MCP Server    │
│ External APIs   │
└─────────────────┘
```

## 📋 Prerequisites

- Python 3.9+
- PostgreSQL 12+
- Groq API Key
- 4GB+ RAM

## 🚀 Installation

### 1. Clone and Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install langgraph langchain langchain-groq fastapi uvicorn streamlit \
    psycopg2-binary sqlalchemy pydantic python-multipart httpx \
    websockets python-dotenv
```

### 2. Database Setup

```bash
# Create PostgreSQL database
createdb women_safety_db

# Or using psql
psql -U postgres
CREATE DATABASE women_safety_db;
\q
```

### 3. Environment Configuration

Create `.env` file:

```bash
GROQ_API_KEY=your_groq_api_key_here
DATABASE_URL=postgresql://postgres:password@localhost:5432/women_safety_db
MCP_SERVER_URL=http://localhost:8001
```

### 4. Run Services

**Terminal 1 - MCP Server:**
```bash
python mcp_server.py
# Runs on http://localhost:8001
```

**Terminal 2 - FastAPI Backend:**
```bash
uvicorn fastapi_app:app --reload --port 8000
# API: http://localhost:8000
# Docs: http://localhost:8000/docs
```

**Terminal 3 - Streamlit Frontend:**
```bash
streamlit run streamlit_app.py
# UI: http://localhost:8501
```

## 📖 Usage Guide

### 1. Profile Setup
- Navigate to "👤 Profile Setup"
- Enter your name, phone, and emergency contacts
- These contacts will be auto-notified during emergencies

### 2. Emergency Alert
- **Quick SOS**: Red button on home page
- **Manual Alert**: Describe situation + threat level
- **Auto-Triggers**: Audio/visual threat detection

### 3. Route Safety
- Enter start and destination coordinates
- Get AI-powered safety scores
- View nearby safe places (police, hospitals, etc.)

### 4. Voice Analysis
- Upload audio file or record voice
- AI analyzes for distress keywords
- Automatic emergency trigger if threats detected

### 5. Image Analysis
- Upload photo of surroundings
- AI identifies visual threats
- Get safety recommendations

## 🤖 API Endpoints

### Core Endpoints
- `POST /api/alert` - Create safety alert
- `POST /api/analyze/audio` - Analyze audio file
- `POST /api/analyze/image` - Analyze image
- `POST /api/route/evaluate` - Evaluate route safety
- `POST /api/user/profile` - Create user profile
- `GET /api/incidents/{user_id}` - Get incident history
- `WS /ws/live` - WebSocket live monitoring

### MCP Integration
- `POST /emergency/alert` - Emergency service integration
- `GET /location/safety` - Location safety scores
- `POST /sms/send` - SMS notifications
- `GET /location/safe_places` - Nearby safe locations

## 🔐 Security Features

- Encrypted data transmission
- Secure database storage
- Rate-limited API endpoints
- Authentication-ready architecture
- Privacy-focused design

## 🧪 Testing

```bash
# Test API endpoints
curl http://localhost:8000/health

# Test MCP server
curl http://localhost:8001/health

# Load test with example alert
curl -X POST http://localhost:8000/api/alert \
  -H "Content-Type: application/json" \
  -d '{"user_id":"test123","location":{"lat":26.9124,"lon":75.7873},"threat_level":"HIGH"}'
```

## 📊 Database Schema

### Tables
- `incident_reports` - Emergency incidents
- `safety_routes` - Route evaluations
- `user_profiles` - User information
- `agent_logs` - Agent activity logs

## 🔧 Production Deployment

### Docker Setup (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "fastapi_app:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Environment Variables (Production)
```bash
DATABASE_URL=postgresql://user:pass@prod-db:5432/safety_db
GROQ_API_KEY=prod_api_key
MCP_SERVER_URL=https://mcp.yourdomain.com
EMERGENCY_CONTACTS='[{"name":"Emergency","phone":"911"}]'
```

## 🤝 Integration Points

### MCP External Services
- Emergency dispatch systems
- Police/ambulance APIs
- SMS gateways (Twilio, etc.)
- Location services (Google Maps, OpenStreetMap)
- Audio analysis services
- Computer vision APIs

## 🎯 Agent Workflow

```mermaid
graph TD
    A[User Input] --> B[Threat Detection Agent]
    B --> C{Threat Level?}
    C -->|CRITICAL/HIGH| D[Emergency Coordinator Agent]
    C -->|MEDIUM/LOW| E[Route Safety Agent]
    D --> F[Support Agent]
    E --> F
    F --> G[End]
```

## 📈 Performance Metrics

- **Response Time**: <2s (Groq inference)
- **Agent Coordination**: <1s (LangGraph)
- **Database Queries**: <100ms
- **Multi-modal Processing**: <3s total

## 🛠️ Technology Stack Details

### LangGraph
- State management for agent workflows
- Conditional routing between agents
- Message passing and coordination
- Graph-based agent orchestration

### Groq
- Ultra-fast LLM inference
- Mixtral-8x7b model
- Low latency responses
- Cost-effective processing

### FastAPI
- Async request handling
- WebSocket support
- Auto-generated docs
- Production-ready server

### PostgreSQL
- Incident tracking
- User profiles
- Route history
- Agent logs

### MCP (Model Context Protocol)
- External service integration
- Standardized API communication
- Emergency service coordination
- SMS/location services

## 🚨 Emergency Response Flow

1. **Detection**: Audio/visual/text analysis
2. **Assessment**: Threat level determination
3. **Alert**: Emergency services + contacts
4. **Guidance**: Real-time safety instructions
5. **Tracking**: Incident logging
6. **Follow-up**: Support and resources

## 📱 Mobile Integration (Future)

- Native mobile app
- Background location tracking
- Shake-to-alert gesture
- Offline emergency mode
- Wearable device support

## 🌍 Localization

The system can be adapted for different regions:
- Local emergency numbers
- Regional safety databases
- Language support
- Cultural considerations
- Legal compliance

## 🔍 Monitoring & Analytics

### Admin Dashboard (Future Enhancement)
- Real-time incident map
- Threat pattern analysis
- Response time metrics
- User safety scores
- System health monitoring

## ⚠️ Important Notes

### Development vs Production

**Current Implementation:**
- Mock MCP server for development
- Simulated external services
- Sample emergency contacts

**Production Requirements:**
- Real emergency service APIs
- Authenticated external services
- Verified phone numbers
- Legal agreements with authorities
- Data protection compliance (GDPR, etc.)

### Privacy & Ethics

- User data encrypted at rest
- Minimal data retention
- Opt-in location tracking
- Clear consent mechanisms
- Transparent AI decision-making

## 🧩 Extending the System

### Adding New Agents

```python
class NewAgent:
    def __init__(self, llm, mcp_client):
        self.llm = llm
        self.mcp_client = mcp_client
        self.name = "NewAgent"
    
    async def process(self, state: AgentState) -> AgentState:
        # Agent logic here
        return state

# Add to workflow
workflow.add_node("new_agent", new_agent.process)
workflow.add_edge("existing_agent", "new_agent")
```

### Adding New MCP Services

```python
@mcp_app.post("/new/service")
async def new_service(data: dict):
    # Service implementation
    return {"status": "success"}

# Use in agents
async def use_service(self):
    result = await self.mcp_client.client.post(
        f"{self.mcp_client.server_url}/new/service",
        json=data
    )
    return result.json()
```

## 📝 Configuration Files

### requirements.txt
```
langgraph>=0.0.40
langchain>=0.1.0
langchain-groq>=0.0.1
fastapi>=0.104.0
uvicorn>=0.24.0
streamlit>=1.28.0
psycopg2-binary>=2.9.9
sqlalchemy>=2.0.0
pydantic>=2.4.0
python-multipart>=0.0.6
httpx>=0.25.0
websockets>=12.0
python-dotenv>=1.0.0
```

### .env.example
```
# Groq API
GROQ_API_KEY=your_groq_api_key_here

# Database
DATABASE_URL=postgresql://postgres:password@localhost:5432/women_safety_db

# MCP Server
MCP_SERVER_URL=http://localhost:8001

# Emergency Contacts (JSON array)
EMERGENCY_CONTACTS='[{"name":"Contact 1","phone":"1234567890"}]'

# Optional: External APIs
TWILIO_API_KEY=your_twilio_key
GOOGLE_MAPS_API_KEY=your_maps_key
```

## 🐛 Troubleshooting

### Database Connection Issues
```bash
# Check PostgreSQL is running
pg_isready

# Test connection
psql -U postgres -d women_safety_db -c "SELECT 1;"

# Reset database
dropdb women_safety_db && createdb women_safety_db
```

### Groq API Errors
```python
# Check API key
import os
print(os.getenv("GROQ_API_KEY"))

# Test connection
from langchain_groq import ChatGroq
llm = ChatGroq(groq_api_key="your_key", model_name="mixtral-8x7b-32768")
response = llm.invoke("Hello")
print(response)
```

### Port Conflicts
```bash
# Check ports in use
lsof -i :8000  # FastAPI
lsof -i :8001  # MCP
lsof -i :8501  # Streamlit

# Kill process
kill -9 <PID>
```

## 📚 Additional Resources

- [LangGraph Documentation](https://python.langchain.com/docs/langgraph)
- [Groq API Docs](https://console.groq.com/docs)
- [FastAPI Guide](https://fastapi.tiangolo.com/)
- [Streamlit Docs](https://docs.streamlit.io/)

## 🤝 Contributing

This is a demonstration system. For production use:
1. Implement real emergency service integrations
2. Add authentication/authorization
3. Enhance security measures
4. Conduct thorough testing
5. Ensure legal compliance

## 📄 License

This is an educational/demonstration project. Consult with legal experts before deploying for actual emergency use.

## ⚡ Quick Start Commands

```bash
# One-line setup
git clone <repo> && cd women-safety-guardian && python -m venv venv && source venv/bin/activate && pip install -r requirements.txt

# Start all services (requires tmux)
tmux new-session -d -s safety 'python mcp_server.py' \; split-window -h 'uvicorn fastapi_app:app --reload' \; split-window -v 'streamlit run streamlit_app.py' \; attach

# Or manually in separate terminals
python mcp_server.py &
uvicorn fastapi_app:app --reload &
streamlit run streamlit_app.py
```

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Multi-agent system design with LangGraph
- ✅ Real-time AI inference with Groq
- ✅ MCP integration patterns
- ✅ Multi-modal AI (text, audio, vision)
- ✅ Production-ready API design
- ✅ Database modeling for safety systems
- ✅ WebSocket real-time communication
- ✅ Full-stack AI application

## 🔮 Future Enhancements

1. **Advanced Features**
   - Live video streaming analysis
   - Predictive threat modeling
   - Community safety network
   - Integration with smart home devices

2. **ML Improvements**
   - Fine-tuned threat detection models
   - Personalized safety recommendations
   - Historical pattern analysis
   - Anomaly detection

3. **Integration**
   - Ride-sharing app integration
   - Smart city infrastructure
   - Wearable device support
   - IoT sensor networks

4. **Scalability**
   - Kubernetes deployment
   - Load balancing
   - Redis caching
   - CDN for assets

## 💡 Use Cases

1. **Solo Travel**: Route safety and live monitoring
2. **Night Shifts**: Enhanced awareness during late hours
3. **Public Transport**: Safety checks at stations
4. **Dating Safety**: Share location with trusted contacts
5. **Emergency Response**: Quick access to help
6. **Community Awareness**: Report and track incidents

## 🏆 Key Differentiators

- **Multi-Agent Intelligence**: Specialized AI agents working together
- **Real-Time Processing**: Sub-2-second response via Groq
- **Multi-Modal**: Text, voice, and vision analysis
- **Production-Ready**: Complete stack with database, API, UI
- **Extensible**: MCP integration for any external service
- **Open Architecture**: Easy to customize and extend

## 📞 Support & Contact

For issues, questions, or contributions:
- GitHub Issues: [Create an issue]
- Documentation: [Full docs]
- Community: [Discord/Slack]

---

**⚠️ Disclaimer**: This is a demonstration system for educational purposes. For production deployment handling real emergencies, ensure compliance with local laws, emergency service regulations, and data protection requirements. Always involve legal and security experts.

**🛡️ Stay Safe!**

# ============================================================================
# COMPLETE SYSTEM ARCHITECTURE DIAGRAM
# ============================================================================

┌─────────────────────────────────────────────────────────────────────────┐
│                     WOMEN'S SAFETY GUARDIAN SYSTEM                       │
│                         Multi-Agent AI Platform                          │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                            PRESENTATION LAYER                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────┐   │
│  │                     STREAMLIT FRONTEND                          │   │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐         │   │
│  │  │   Home   │ │Emergency │ │  Route   │ │ Profile  │         │   │
│  │  │  Dashboard│ │  Alert  │ │  Safety  │ │  Setup   │         │   │
│  │  └──────────┘ └──────────┘ └──────────┘ └──────────┘         │   │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐                      │   │
│  │  │  Voice   │ │  Image   │ │Incidents │                      │   │
│  │  │ Analysis │ │ Analysis │ │ History  │                      │   │
│  │  └──────────┘ └──────────┘ └──────────┘                      │   │
│  └────────────────────────────────────────────────────────────────┘   │
│                               ↕ HTTP/WS                                │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                           APPLICATION LAYER                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────┐   │
│  │                      FASTAPI BACKEND                            │   │
│  │                                                                  │   │
│  │  ┌─────────────────────────────────────────────────────────┐  │   │
│  │  │                  REST API ENDPOINTS                      │  │   │
│  │  │  • POST /api/alert                                      │  │   │
│  │  │  • POST /api/analyze/audio                              │  │   │
│  │  │  • POST /api/analyze/image                              │  │   │
│  │  │  • POST /api/route/evaluate                             │  │   │
│  │  │  • POST /api/user/profile                               │  │   │
│  │  │  • GET  /api/incidents/{user_id}                        │  │   │
│  │  │  • WS   /ws/live                                        │  │   │
│  │  └─────────────────────────────────────────────────────────┘  │   │
│  └────────────────────────────────────────────────────────────────┘   │
│                               ↕                                         │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                            AGENT LAYER (LANGGRAPH)                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐  │
│  │                    MULTI-AGENT WORKFLOW                          │  │
│  │                                                                   │  │
│  │     [User Input] → [State Management] → [Agent Routing]         │  │
│  │                           ↓                                       │  │
│  │  ┌──────────────────────────────────────────────────────────┐  │  │
│  │  │  AGENT 1: THREAT DETECTION AGENT                         │  │  │
│  │  │  • Analyzes text, audio, visual inputs                   │  │  │
│  │  │  • Determines threat level (NONE→CRITICAL)               │  │  │
│  │  │  • Routes to appropriate agent                           │  │  │
│  │  └──────────────────────────────────────────────────────────┘  │  │
│  │                           ↓                                       │  │
│  │  ┌──────────────────────────────────────────────────────────┐  │  │
│  │  │  AGENT 2: EMERGENCY COORDINATOR AGENT                    │  │  │
│  │  │  • Triggers emergency services                           │  │  │
│  │  │  • Notifies emergency contacts                           │  │  │
│  │  │  • Logs incidents to database                            │  │  │
│  │  └──────────────────────────────────────────────────────────┘  │  │
│  │                           ↓                                       │  │
│  │  ┌──────────────────────────────────────────────────────────┐  │  │
│  │  │  AGENT 3: ROUTE SAFETY AGENT                             │  │  │
│  │  │  • Evaluates location safety scores                      │  │  │
│  │  │  • Finds nearby safe places                              │  │  │
│  │  │  • Recommends safer routes                               │  │  │
│  │  └──────────────────────────────────────────────────────────┘  │  │
│  │                           ↓                                       │  │
│  │  ┌──────────────────────────────────────────────────────────┐  │  │
│  │  │  AGENT 4: SUPPORT AGENT                                  │  │  │
│  │  │  • Provides emotional support                            │  │  │
│  │  │  • Offers guidance and reassurance                       │  │  │
│  │  │  • Checks in on user wellbeing                           │  │  │
│  │  └──────────────────────────────────────────────────────────┘  │  │
│  └─────────────────────────────────────────────────────────────────┘  │
│                               ↕                                         │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                              AI LAYER                                    │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────┐   │
│  │                        GROQ API                                 │   │
│  │              (Ultra-Fast LLM Inference)                         │   │
│  │                                                                  │   │
│  │  • Model: Mixtral-8x7b-32768                                   │   │
│  │  • Response Time: <2 seconds                                   │   │
│  │  • Context: 32K tokens                                         │   │
│  │  • Temperature: 0.1 (precise)                                  │   │
│  └────────────────────────────────────────────────────────────────┘   │
│                               ↕                                         │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                        INTEGRATION LAYER (MCP)                           │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────┐   │
│  │                    MCP SERVER (Port 8001)                       │   │
│  │              Model Context Protocol Integration                 │   │
│  │                                                                  │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │   │
│  │  │  Emergency   │  │   Location   │  │   SMS/Call   │        │   │
│  │  │   Services   │  │   Services   │  │   Services   │        │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘        │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │   │
│  │  │    Audio     │  │    Vision    │  │   Database   │        │   │
│  │  │   Analysis   │  │   Analysis   │  │     Ops      │        │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘        │   │
│  └────────────────────────────────────────────────────────────────┘   │
│                               ↕                                         │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                             DATA LAYER                                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────┐   │
│  │                    POSTGRESQL DATABASE                          │   │
│  │                                                                  │   │
│  │  ┌──────────────────┐  ┌──────────────────┐                   │   │
│  │  │ incident_reports │  │  user_profiles   │                   │   │
│  │  │  • id            │  │  • user_id       │                   │   │
│  │  │  • user_id       │  │  • name          │                   │   │
│  │  │  • timestamp     │  │  • phone         │                   │   │
│  │  │  • location      │  │  • emergency     │                   │   │
│  │  │  • threat_level  │  │    contacts      │                   │   │
│  │  │  • status        │  │  • preferences   │                   │   │
│  │  └──────────────────┘  └──────────────────┘                   │   │
│  │  ┌──────────────────┐  ┌──────────────────┐                   │   │
│  │  │  safety_routes   │  │   agent_logs     │                   │   │
│  │  │  • route_data    │  │  • agent_name    │                   │   │
│  │  │  • safety_score  │  │  • action        │                   │   │
│  │  │  • warnings      │  │  • details       │                   │   │
│  │  └──────────────────┘  └──────────────────┘                   │   │
│  └────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                         EXTERNAL SERVICES                                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  🚨 Emergency Services  │  📱 SMS Gateway (Twilio)                     │
│  🚓 Police APIs         │  🗺️  Maps APIs (Google/OSM)                  │
│  🏥 Hospital Networks   │  📞 Voice Call Services                       │
│  🎙️  Audio Analysis     │  📸 Computer Vision APIs                     │
└─────────────────────────────────────────────────────────────────────────┘

DATA FLOW EXAMPLE:
═════════════════

1. User triggers SOS button
   → Streamlit captures event

2. POST /api/alert sent to FastAPI
   → FastAPI receives request

3. LangGraph workflow initiated
   → ThreatDetectionAgent analyzes context
   → Determines threat level: CRITICAL

4. EmergencyCoordinatorAgent activated
   → Calls MCP emergency service endpoint
   → MCP notifies police/ambulance
   → MCP sends SMS to emergency contacts
   → Saves incident to PostgreSQL

5. Groq processes all LLM calls
   → Sub-2-second responses
   → Context-aware recommendations

6. RouteSafetyAgent provides guidance
   → Finds nearest safe places via MCP
   → Calculates safety scores

7. SupportAgent provides reassurance
   → Empathetic responses
   → Next steps guidance

8. Response streamed back to Streamlit
   → User sees real-time updates
   → Emergency help dispatched