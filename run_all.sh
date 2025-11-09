#!/bin/bash

# Women's Safety Guardian - Startup Script

echo "🛡️ Starting Women's Safety Guardian System..."

# Check Python version
python3 --version

# Install dependencies
echo "📦 Installing dependencies..."
pip install -q langgraph langchain langchain-groq fastapi uvicorn streamlit psycopg2-binary sqlalchemy pydantic python-multipart httpx websockets

# Set environment variables (edit these!)
export GROQ_API_KEY="your_groq_api_key_here"
export DATABASE_URL="postgresql://postgres:password@localhost:5432/women_safety_db"
export MCP_SERVER_URL="http://localhost:8001"

python3 -c "from database import init_db; init_db()" 2>/dev/null


# Start MCP Server
echo "🔌 Starting MCP Server on port 8001..."
python3 -c "from mcp_server import mcp_app; import uvicorn; uvicorn.run(mcp_app, host='0.0.0.0', port=8001)" &
MCP_PID=$!

sleep 2

# Start FastAPI Backend
echo "🚀 Starting FastAPI Backend on port 8000..."
python3 -c "from fastapi_app import app; import uvicorn; uvicorn.run(app, host='0.0.0.0', port=8000)" &
API_PID=$!

sleep 2

# Start Streamlit Frontend
echo "🎨 Starting Streamlit Frontend on port 8501..."
streamlit run streamlit_app.py &
STREAMLIT_PID=$!

echo ""
echo "✅ All services started!"
echo ""
echo "📝 Service URLs:"
echo "   - Frontend (Streamlit): http://localhost:8501"
echo "   - Backend API (FastAPI): http://localhost:8000"
echo "   - MCP Server: http://localhost:8001"
echo "   - API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""

# Wait for user interrupt
trap "kill $MCP_PID $API_PID $STREAMLIT_PID; exit" INT
wait