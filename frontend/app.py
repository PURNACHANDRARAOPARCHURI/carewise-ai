import streamlit as st
import requests

st.set_page_config(
    page_title="HealthAssist-AI | Medical Document Intelligence",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling (Vanilla CSS Injection for modern healthcare theme)
st.markdown("""
<style>
    .main-header {
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(90deg, #0284c7 0%, #0ea5e9 50%, #06b6d4 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #64748b;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #ffffff;
        padding: 1.5rem;
        border-radius: 16px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
        border: 1px solid #e2e8f0;
        text-align: center;
    }
    .metric-value {
        font-size: 2.2rem;
        font-weight: 700;
        color: #0284c7;
    }
    .metric-label {
        font-size: 0.95rem;
        color: #475569;
        margin-top: 0.3rem;
    }
    .agent-pill {
        display: inline-block;
        background-color: #e0f2fe;
        color: #0369a1;
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin: 4px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">HealthAssist-AI Platform</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Multi-Agent Medical Document Intelligence & Radiographic Reasoning System</div>', unsafe_allow_html=True)

# Top Bar Metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">6 Agents</div>
        <div class="metric-label">LangGraph Workflow Engine</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">DenseNet121</div>
        <div class="metric-label">Deep CNN Image Model</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">Gemini 1.5</div>
        <div class="metric-label">Medical Reasoning Engine</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">PostgreSQL</div>
        <div class="metric-label">BGE Vector DB Store</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

st.subheader("⚡ Active Multi-Agent System Architecture")
st.markdown("""
The system orchestrates multi-modal data processing via 6 dedicated LangGraph sub-agents:
""")

m1, m2, m3, m4, m5, m6 = st.columns(6)
with m1:
    st.markdown('<div class="agent-pill">🎯 Coordinator</div>', unsafe_allow_html=True)
with m2:
    st.markdown('<div class="agent-pill">📑 Doc Analysis</div>', unsafe_allow_html=True)
with m3:
    st.markdown('<div class="agent-pill">🔎 Retriever (BGE)</div>', unsafe_allow_html=True)
with m4:
    st.markdown('<div class="agent-pill">🩻 DenseNet121</div>', unsafe_allow_html=True)
with m5:
    st.markdown('<div class="agent-pill">♊ Gemini Reasoner</div>', unsafe_allow_html=True)
with m6:
    st.markdown('<div class="agent-pill">🛡️ Response Validator</div>', unsafe_allow_html=True)

st.markdown("---")
st.info("👈 Select a module from the left sidebar navigation to begin analyzing reports, uploading medical images, or querying the AI assistant.")
