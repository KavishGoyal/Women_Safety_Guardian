import streamlit as st
import requests
import time
from datetime import datetime

API_BASE_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Women's Safety Guardian",
    page_icon="🛡️",
    layout="wide"
)

# Initialize session state
if "user_id" not in st.session_state:
    st.session_state.user_id = f"user_{int(time.time())}"
if "location" not in st.session_state:
    st.session_state.location = {"lat": 26.9124, "lon": 75.7873}  # Jaipur
if "incidents" not in st.session_state:
    st.session_state.incidents = []

# Sidebar
st.sidebar.title("🛡️ Safety Guardian")
st.sidebar.write(f"**User ID:** {st.session_state.user_id}")

# Main navigation
page = st.sidebar.radio("Navigation", [
    "🏠 Home",
    "🚨 Emergency Alert",
    "🗺️ Route Safety",
    "📊 My Incidents",
    "👤 Profile Setup",
    "🎙️ Voice Analysis",
    "📸 Image Analysis"
])

# ============================================================================
# HOME PAGE
# ============================================================================

if page == "🏠 Home":
    st.title("Women's Safety Guardian System")
    st.markdown("""
    ### 🤖 Multi-Agent AI Protection System
    
    Your personal safety companion powered by advanced AI agents:
    
    - **🔍 Threat Detection Agent**: Analyzes audio, visual, and contextual data
    - **🚑 Emergency Coordinator Agent**: Coordinates rapid emergency response
    - **🗺️ Route Safety Agent**: Evaluates and suggests safe travel routes
    - **💬 Support Agent**: Provides guidance and emotional support
    
    #### Features:
    - ✅ Real-time threat detection (audio, visual, text)
    - ✅ Automatic emergency service alerts
    - ✅ Emergency contact notifications
    - ✅ Safe route recommendations
    - ✅ Live location monitoring
    - ✅ Incident history tracking
    """)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Active Agents", "4", "All Online")
    
    with col2:
        st.metric("Response Time", "<2s", "via Groq")
    
    with col3:
        st.metric("System Status", "🟢", "Operational")
    
    # Quick SOS Button
    st.markdown("---")
    st.markdown("### Quick Actions")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🚨 EMERGENCY SOS", type="primary", use_container_width=True):
            with st.spinner("🚨 Alerting all systems..."):
                response = requests.post(
                    f"{API_BASE_URL}/api/alert",
                    json={
                        "user_id": st.session_state.user_id,
                        "location": st.session_state.location,
                        "message": "SOS button pressed - immediate assistance needed",
                        "threat_level": "CRITICAL"
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    st.success("✅ Emergency services notified!")
                    st.success("✅ Emergency contacts alerted!")
                    
                    for msg in data.get("messages", []):
                        st.info(msg)
    
    with col2:
        if st.button("📍 Check Current Location Safety", use_container_width=True):
            with st.spinner("Analyzing location..."):
                response = requests.post(
                    f"{API_BASE_URL}/api/route/evaluate",
                    json={
                        "user_id": st.session_state.user_id,
                        "start_location": st.session_state.location,
                        "end_location": st.session_state.location
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    route_data = data.get("route_data", {})
                    safety_score = route_data.get("safety_score", 0.5)
                    
                    st.metric("Safety Score", f"{safety_score:.2f}/1.0")
                    
                    for rec in data.get("recommendations", []):
                        st.write(rec)

# ============================================================================
# EMERGENCY ALERT PAGE
# ============================================================================

elif page == "🚨 Emergency Alert":
    st.title("🚨 Emergency Alert System")
    
    st.warning("⚠️ Use this for immediate threats or unsafe situations")
    
    col1, col2 = st.columns(2)
    
    with col1:
        alert_message = st.text_area(
            "Describe the situation (optional)",
            placeholder="e.g., Being followed, feels unsafe, etc."
        )
    
    with col2:
        threat_level = st.selectbox(
            "Threat Level",
            ["LOW", "MEDIUM", "HIGH", "CRITICAL"]
        )
        
        lat = st.number_input("Latitude", value=st.session_state.location["lat"], format="%.6f")
        lon = st.number_input("Longitude", value=st.session_state.location["lon"], format="%.6f")
    
    if st.button("🚨 SEND EMERGENCY ALERT", type="primary", use_container_width=True):
        with st.spinner("🚨 Processing emergency alert through multi-agent system..."):
            response = requests.post(
                f"{API_BASE_URL}/api/alert",
                json={
                    "user_id": st.session_state.user_id,
                    "location": {"lat": lat, "lon": lon},
                    "message": alert_message or "Emergency alert triggered",
                    "threat_level": threat_level
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                
                st.success(f"✅ Alert processed! Threat Level: {data['threat_level']}")
                
                if data.get("emergency_triggered"):
                    st.error("🚨 EMERGENCY SERVICES NOTIFIED")
                    st.error("🚨 EMERGENCY CONTACTS ALERTED")
                
                st.markdown("### 🤖 Agent Responses:")
                
                for msg in data.get("messages", []):
                    if "[ThreatDetectionAgent]" in msg:
                        st.info(f"🔍 **Threat Detection Agent**\n\n{msg}")
                    elif "[EmergencyCoordinatorAgent]" in msg:
                        st.error(f"🚑 **Emergency Coordinator**\n\n{msg}")
                    elif "[RouteSafetyAgent]" in msg:
                        st.warning(f"🗺️ **Route Safety Agent**\n\n{msg}")
                    elif "[SupportAgent]" in msg:
                        st.success(f"💬 **Support Agent**\n\n{msg}")

# ============================================================================
# ROUTE SAFETY PAGE
# ============================================================================

elif page == "🗺️ Route Safety":
    st.title("🗺️ Route Safety Analyzer")
    
    st.markdown("Get AI-powered safety analysis and recommendations for your route")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📍 Starting Location")
        start_lat = st.number_input("Start Latitude", value=26.9124, format="%.6f", key="start_lat")
        start_lon = st.number_input("Start Longitude", value=75.7873, format="%.6f", key="start_lon")
    
    with col2:
        st.subheader("🎯 Destination")
        end_lat = st.number_input("End Latitude", value=26.9200, format="%.6f", key="end_lat")
        end_lon = st.number_input("End Longitude", value=75.7900, format="%.6f", key="end_lon")
    
    if st.button("🔍 Analyze Route Safety", type="primary", use_container_width=True):
        with st.spinner("🤖 Route Safety Agent analyzing..."):
            response = requests.post(
                f"{API_BASE_URL}/api/route/evaluate",
                json={
                    "user_id": st.session_state.user_id,
                    "start_location": {"lat": start_lat, "lon": start_lon},
                    "end_location": {"lat": end_lat, "lon": end_lon}
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                route_data = data.get("route_data", {})
                
                # Display safety score
                safety_score = route_data.get("safety_score", 0.5)
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Safety Score", f"{safety_score:.2f}/1.0")
                
                with col2:
                    safe_places = route_data.get("safe_places", [])
                    st.metric("Nearby Safe Places", len(safe_places))
                
                with col3:
                    status = "🟢 Safe" if safety_score > 0.7 else "🟡 Caution" if safety_score > 0.4 else "🔴 Unsafe"
                    st.metric("Route Status", status)
                
                # Display recommendations
                st.markdown("### 🤖 Agent Recommendations:")
                for rec in data.get("recommendations", []):
                    st.info(rec)
                
                # Display safe places
                if safe_places:
                    st.markdown("### 🏥 Nearby Safe Places:")
                    for place in safe_places[:5]:
                        st.write(f"- **{place.get('name', 'Unknown')}** - {place.get('type', 'Safe location')}")

# ============================================================================
# MY INCIDENTS PAGE
# ============================================================================

elif page == "📊 My Incidents":
    st.title("📊 My Incident History")
    
    if st.button("🔄 Refresh Incidents"):
        response = requests.get(f"{API_BASE_URL}/api/incidents/{st.session_state.user_id}")
        
        if response.status_code == 200:
            data = response.json()
            st.session_state.incidents = data.get("incidents", [])
    
    if st.session_state.incidents:
        st.markdown(f"### Total Incidents: {len(st.session_state.incidents)}")
        
        for incident in st.session_state.incidents:
            with st.expander(f"🚨 {incident['threat_level']} - {incident['timestamp']}"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write(f"**Threat Level:** {incident['threat_level']}")
                    st.write(f"**Status:** {incident['status']}")
                
                with col2:
                    location = incident.get('location', {})
                    st.write(f"**Location:** {location.get('lat', 'N/A')}, {location.get('lon', 'N/A')}")
                    st.write(f"**Incident ID:** {incident['id']}")
    else:
        st.info("No incidents recorded. Stay safe! 🛡️")

# ============================================================================
# PROFILE SETUP PAGE
# ============================================================================

elif page == "👤 Profile Setup":
    st.title("👤 User Profile Setup")
    
    st.markdown("Configure your profile and emergency contacts")
    
    with st.form("profile_form"):
        name = st.text_input("Full Name")
        phone = st.text_input("Phone Number")
        
        st.subheader("Emergency Contacts")
        
        contact1_name = st.text_input("Contact 1 Name")
        contact1_phone = st.text_input("Contact 1 Phone")
        
        contact2_name = st.text_input("Contact 2 Name")
        contact2_phone = st.text_input("Contact 2 Phone")
        
        contact3_name = st.text_input("Contact 3 Name")
        contact3_phone = st.text_input("Contact 3 Phone")
        
        submitted = st.form_submit_button("💾 Save Profile")
        
        if submitted:
            emergency_contacts = []
            
            if contact1_name and contact1_phone:
                emergency_contacts.append({"name": contact1_name, "phone": contact1_phone})
            if contact2_name and contact2_phone:
                emergency_contacts.append({"name": contact2_name, "phone": contact2_phone})
            if contact3_name and contact3_phone:
                emergency_contacts.append({"name": contact3_name, "phone": contact3_phone})
            
            response = requests.post(
                f"{API_BASE_URL}/api/user/profile",
                json={
                    "user_id": st.session_state.user_id,
                    "name": name,
                    "phone": phone,
                    "emergency_contacts": emergency_contacts
                }
            )
            
            if response.status_code == 200:
                st.success("✅ Profile saved successfully!")

# ============================================================================
# VOICE ANALYSIS PAGE
# ============================================================================

elif page == "🎙️ Voice Analysis":
    st.title("🎙️ Voice Analysis")
    
    st.markdown("""
    ### Real-time Audio Threat Detection
    Upload or record audio to analyze for distress signals
    """)
    
    audio_file = st.file_uploader("Upload Audio File", type=["wav", "mp3", "m4a"])
    
    col1, col2 = st.columns(2)
    
    with col1:
        lat = st.number_input("Current Latitude", value=st.session_state.location["lat"], format="%.6f", key="audio_lat")
    
    with col2:
        lon = st.number_input("Current Longitude", value=st.session_state.location["lon"], format="%.6f", key="audio_lon")
    
    if audio_file is not None:
        st.audio(audio_file)
        
        if st.button("🔍 Analyze Audio", type="primary"):
            with st.spinner("🤖 Threat Detection Agent analyzing audio..."):
                files = {"audio": audio_file.getvalue()}
                data = {
                    "user_id": st.session_state.user_id,
                    "location": str({"lat": lat, "lon": lon})
                }
                
                response = requests.post(
                    f"{API_BASE_URL}/api/analyze/audio",
                    files=files,
                    data=data
                )
                
                if response.status_code == 200:
                    result = response.json()
                    analysis = result.get("analysis", {})
                    
                    if analysis.get("distress_detected"):
                        st.error("🚨 DISTRESS SIGNALS DETECTED!")
                        st.error("Emergency protocols activated automatically")
                        
                        keywords = analysis.get("keywords", [])
                        if keywords:
                            st.warning(f"Alert keywords detected: {', '.join(keywords)}")
                        
                        # Show agent responses if emergency triggered
                        if result.get("status") == "emergency_triggered":
                            response_data = result.get("response", {})
                            for msg in response_data.get("messages", []):
                                st.info(msg)
                    else:
                        st.success("✅ No distress signals detected")
                        st.info("Audio analysis complete - no threats identified")

# ============================================================================
# IMAGE ANALYSIS PAGE
# ============================================================================

elif page == "📸 Image Analysis":
    st.title("📸 Image Analysis")
    
    st.markdown("""
    ### Visual Threat Detection
    Upload an image to analyze for potential threats
    """)
    
    image_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])
    
    col1, col2 = st.columns(2)
    
    with col1:
        lat = st.number_input("Current Latitude", value=st.session_state.location["lat"], format="%.6f", key="image_lat")
    
    with col2:
        lon = st.number_input("Current Longitude", value=st.session_state.location["lon"], format="%.6f", key="image_lon")
    
    if image_file is not None:
        st.image(image_file, caption="Uploaded Image", use_container_width=True)
        
        if st.button("🔍 Analyze Image", type="primary"):
            with st.spinner("🤖 Threat Detection Agent analyzing image..."):
                files = {"image": image_file.getvalue()}
                data = {
                    "user_id": st.session_state.user_id,
                    "location": str({"lat": lat, "lon": lon})
                }
                
                response = requests.post(
                    f"{API_BASE_URL}/api/analyze/image",
                    files=files,
                    data=data
                )
                
                if response.status_code == 200:
                    result = response.json()
                    analysis = result.get("analysis", {})
                    
                    threats = analysis.get("threats_detected", [])
                    
                    if threats:
                        st.warning(f"⚠️ {len(threats)} potential threat(s) detected")
                        
                        for threat in threats:
                            st.error(f"🚨 {threat}")
                        
                        # Show agent responses
                        if result.get("status") == "threats_analyzed":
                            response_data = result.get("response", {})
                            st.markdown("### 🤖 Agent Analysis:")
                            for msg in response_data.get("messages", []):
                                st.info(msg)
                    else:
                        st.success("✅ No threats detected in image")
                        st.info("Image analysis complete - environment appears safe")

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("""
### 🛡️ System Info
- **LangGraph**: Multi-agent orchestration
- **Groq**: Ultra-fast AI inference
- **MCP**: External service integration
- **PostgreSQL**: Data persistence

**Emergency Hotlines:**
- Police: 100
- Women Helpline: 1091
- Ambulance: 102
""")