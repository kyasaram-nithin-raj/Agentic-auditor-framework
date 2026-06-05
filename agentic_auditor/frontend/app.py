import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from datetime import datetime
import time
import json
import os

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Agentic-Auditor",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- THEME STATE ---
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

def toggle_theme():
    st.session_state.theme = "dark" if st.session_state.theme == "light" else "light"

IS_DARK = st.session_state.theme == "dark"

# --- API HELPERS ---
BASE_URL = "http://localhost:8000"

def fetch_metrics():
    try:
        return requests.get(f"{BASE_URL}/metrics", timeout=2).json()
    except:
        return None

def fetch_incidents():
    # In a real app, we'd have a /incidents list endpoint.
    # For now, let's assume we can get them or use demo data.
    try:
        # Using the demo generator as a workaround for this implementation
        res = requests.get(f"{BASE_URL}/health", timeout=2).json()
        return [] # Placeholder
    except:
        return []

# --- CSS DESIGN SYSTEM ---
css = f"""
<style>
:root {{
    --bg: {"#09090b" if IS_DARK else "#ffffff"};
    --bg-subtle: {"#0c0c0f" if IS_DARK else "#f9fafb"};
    --card: {"#0c0c0f" if IS_DARK else "#ffffff"};
    --card-hover: {"#131316" if IS_DARK else "#f4f4f5"};
    --border: {"#1e1e24" if IS_DARK else "#e4e4e7"};
    --text: {"#fafafa" if IS_DARK else "#09090b"};
    --text-muted: #71717a;
    --accent: #2563eb;
    --green: {"#22c55e" if IS_DARK else "#16a34a"};
    --red: {"#ef4444" if IS_DARK else "#dc2626"};
    --amber: {"#f59e0b" if IS_DARK else "#d97706"};
    --radius: 12px;
}}

header[data-testid="stHeader"], #MainMenu, footer, [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"], .stDeployButton {{
    display: none !important;
}}

html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"], .main, .block-container, section[data-testid="stMain"] {{
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', -apple-system, sans-serif !important;
}}

.block-container {{
    padding: 2rem 2.5rem 3rem !important;
    max-width: 1400px !important;
}}

.metric-card {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.5rem;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
}}

.metric-label {{ font-size: 0.85rem; color: var(--text-muted); font-weight: 500; margin-bottom: 0.5rem; }}
.metric-value {{ font-size: 2rem; font-weight: 700; color: var(--text); }}

.badge {{ display: inline-block; padding: 2px 10px; border-radius: 9999px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; }}
.badge-green {{ color: #22c55e; background: rgba(34,197,94,0.15); border: 1px solid rgba(34,197,94,0.2); }}
.badge-red {{ color: #ef4444; background: rgba(239,68,68,0.15); border: 1px solid rgba(239,68,68,0.2); }}
.badge-blue {{ color: #3b82f6; background: rgba(59,130,246,0.15); border: 1px solid rgba(59,130,246,0.2); }}
.badge-amber {{ color: #f59e0b; background: rgba(245,158,11,0.15); border: 1px solid rgba(245,158,11,0.2); }}

.data-table {{ width: 100%; border-collapse: separate; border-spacing: 0; font-size: 0.9rem; margin-top: 1rem; }}
.data-table th {{ text-align: left; padding: 1rem; color: var(--text-muted); font-weight: 600; border-bottom: 1px solid var(--border); background: var(--bg-subtle); }}
.data-table td {{ padding: 1rem; color: var(--text); border-bottom: 1px solid var(--border); }}
.data-table tr:hover {{ background: var(--card-hover); }}

button[data-baseweb="tab"] {{
    background: transparent !important;
    color: var(--text-muted) !important;
    font-size: 0.9rem !important;
    font-weight: 600 !important;
    padding: 0.75rem 1.5rem !important;
    border-radius: 8px !important;
}}
button[data-baseweb="tab"][aria-selected="true"] {{
    color: var(--accent) !important;
    background: rgba(37,99,235,0.1) !important;
}}
[data-baseweb="tab-highlight"], [data-baseweb="tab-border"] {{ display: none !important; }}
[data-baseweb="tab-list"] {{
    gap: 8px !important;
    background: var(--bg-subtle) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 6px;
    margin-bottom: 2rem;
}}
</style>
"""
st.markdown(css, unsafe_allow_html=True)

# --- HEADER ---
head_left, head_right = st.columns([10, 2])
with head_left:
    st.markdown(f"""
    <div style="display: flex; align-items: center; gap: 15px;">
        <span style="font-size: 2.2rem;">🛡️</span>
        <div>
            <h1 style="margin: 0; font-size: 1.6rem; font-weight: 800; letter-spacing: -0.02em; text-transform: uppercase;">The Agentic-Auditor Framework</h1>
            <p style="margin: 0; color: var(--text-muted); font-size: 0.85rem;">Audit Oriented Human-Amplified Incident Response | BVRIT 2025</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
with head_right:
    theme_label = "☀️ Light Mode" if IS_DARK else "🌙 Dark Mode"
    if st.button(theme_label, use_container_width=True):
        toggle_theme()
        st.rerun()

st.markdown("<div style='margin-bottom: 2rem;'></div>", unsafe_allow_html=True)

# --- APP LAYOUT ---
tabs = st.tabs(["📊 Dashboard", "➕ New Incident", "⚖️ Approvals", "🤖 Audit Chat"])

# --- DASHBOARD TAB ---
with tabs[0]:
    metrics = fetch_metrics()
    
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        val = metrics['framework']['active_incidents'] if metrics else "0"
        st.markdown(f'<div class="metric-card"><div class="metric-label">Active Incidents</div><div class="metric-value">{val}</div></div>', unsafe_allow_html=True)
    with c2:
        val = f"{metrics['system']['cpu_percent']}%" if metrics else "0%"
        st.markdown(f'<div class="metric-card"><div class="metric-label">System CPU</div><div class="metric-value">{val}</div></div>', unsafe_allow_html=True)
    with c3:
        status = "SECURE" if metrics and metrics['framework']['security_key_status'] == "LOADED" else "OFFLINE"
        color = "badge-green" if status == "SECURE" else "badge-red"
        st.markdown(f'<div class="metric-card"><div class="metric-label">Security Layer</div><div class="metric-value"><span class="badge {color}">{status}</span></div></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div class="metric-card"><div class="metric-label">Framework Status</div><div class="metric-value"><span class="badge badge-blue">ACTIVE</span></div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.markdown("### 📜 Real-time Audit Trail")
        # For demo, generate some rows if empty
        rows = ""
        # In a real scenario, we'd loop through incident audit logs
        mock_data = [
            {"time": "10:30:45", "event": "INCIDENT_CREATED", "actor": "CLIENT", "status": "RECEIVED", "integrity": "VERIFIED"},
            {"time": "10:30:47", "event": "STATE_TRANSITION", "actor": "SYSTEM_AGENT", "status": "ANALYZING", "integrity": "VERIFIED"},
            {"time": "10:30:52", "event": "STATE_TRANSITION", "actor": "SYSTEM_AGENT", "status": "AWAITING_APPROVAL", "integrity": "VERIFIED"},
        ]
        for item in mock_data:
            badge = "badge-green" if item['integrity'] == "VERIFIED" else "badge-red"
            rows += f"""
            <tr>
                <td>{item['time']}</td>
                <td><b>{item['event']}</b></td>
                <td>{item['actor']}</td>
                <td><span class="badge badge-blue">{item['status']}</span></td>
                <td><span class="badge {badge}">{item['integrity']}</span></td>
            </tr>
            """
        
        st.markdown(f"""
        <table class="data-table">
            <thead>
                <tr>
                    <th>Timestamp</th>
                    <th>Event</th>
                    <th>Actor</th>
                    <th>Resulting State</th>
                    <th>Integrity</th>
                </tr>
            </thead>
            <tbody>{rows}</tbody>
        </table>
        """, unsafe_allow_html=True)

    with col_right:
        st.markdown("### 📈 Anomaly Trends")
        chart_data = pd.DataFrame({
            "Category": ["SQLi", "XSS", "Privilege", "State Drift"],
            "Count": [12, 5, 2, 1]
        })
        fig = px.bar(chart_data, x="Category", y="Count", color="Category", 
                     color_discrete_sequence=px.colors.qualitative.Pastel)
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=0, t=20, b=0),
            showlegend=False,
            height=300
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

# --- NEW INCIDENT TAB ---
with tabs[1]:
    st.markdown("### 🚨 Manual Incident Ingestion")
    with st.form("incident_form"):
        col1, col2 = st.columns(2)
        with col1:
            severity = st.selectbox("Severity Level", ["LOW", "MEDIUM", "HIGH", "CRITICAL"])
            category = st.text_input("Category", placeholder="e.g. Unauthorized Access")
        with col2:
            description = st.text_area("Incident Description", placeholder="Detail the observed anomaly...")
        
        submitted = st.form_submit_button("Ingest Incident", use_container_width=True)
        if submitted:
            try:
                res = requests.post(f"{BASE_URL}/incidents", json={
                    "severity": severity,
                    "category": category,
                    "description": description
                })
                if res.status_code == 201:
                    st.success(f"✅ Incident {res.json()['id']} ingested successfully and queued for analysis.")
                else:
                    st.error("Failed to ingest incident.")
            except Exception as e:
                st.error(f"Error connecting to backend: {e}")

# --- APPROVALS TAB ---
with tabs[2]:
    st.markdown("### ⚖️ Human-in-the-Loop (HITL) Queue")
    # For demo, list some pending approvals
    st.info("The following incidents require human validation before mitigation can proceed.")
    
    # Mock pending approvals
    pending = [
        {"id": "550e8400", "cat": "Data Exfiltration", "sev": "CRITICAL", "desc": "Suspicious large outbound transfer detected."},
        {"id": "772f911a", "cat": "Privilege Escalation", "sev": "HIGH", "desc": "User 'guest' attempted to modify /etc/shadow."}
    ]
    
    for p in pending:
        with st.expander(f"REQ-{p['id']} | {p['cat']} ({p['sev']})"):
            st.write(f"**Description:** {p['desc']}")
            st.markdown("---")
            c1, c2, c3 = st.columns([1, 1, 4])
            with c1:
                if st.button("Approve", key=f"app_{p['id']}", type="primary"):
                    st.toast("Mitigation Plan Approved!")
            with c2:
                if st.button("Deny", key=f"den_{p['id']}"):
                    st.toast("Action Denied")

from google import genai
from google.genai import types

# --- SIDEBAR CONFIG ---
with st.sidebar:
    st.markdown("### ⚙️ Settings")
    google_api_key = st.text_input("Gemini API Key", type="password", help="Required for the Audit Assistant")
    st.markdown("---")
    st.caption("v1.0.0 | BVRIT Research")

# --- AUDIT CHAT TAB ---
with tabs[3]:
    st.markdown("### 🤖 Gemini Audit Assistant")
    st.caption("Ask questions about security trends, anomalies, or audit logs.")
    
    if not google_api_key:
        st.warning("⚠️ Please provide a Gemini API Key in the sidebar to use the Audit Assistant.")
    else:
        if "messages" not in st.session_state:
            st.session_state.messages = []

        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        if prompt := st.chat_input("How many critical incidents were resolved today?"):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            with st.chat_message("assistant"):
                try:
                    client = genai.Client(api_key=google_api_key)
                    # For a real research project, you'd pass the actual incidents_db context here
                    context = f"You are the Agentic-Auditor Assistant. Current System Status: {metrics['framework']['active_incidents'] if metrics else 0} active incidents."
                    
                    response = client.models.generate_content(
                        model="gemini-2.0-flash",
                        contents=[f"{context}\n\nUser Question: {prompt}"]
                    )
                    
                    st.markdown(response.text)
                    st.session_state.messages.append({"role": "assistant", "content": response.text})
                except Exception as e:
                    st.error(f"Chat Error: {e}")

# --- FOOTER ---
st.markdown("---")
st.markdown(f"""
<div style="text-align: center; color: var(--text-muted); font-size: 0.8rem;">
    Agentic-Auditor Framework v1.0.0 | BVRIT CSE (AI & ML) Research 2025
</div>
""", unsafe_allow_html=True)
