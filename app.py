import streamlit as st
import pandas as pd
import joblib
import os

# Set global page configurations
st.set_page_config(
    page_title="AI Placement & Career Intelligence",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Shared styling CSS helper
def inject_custom_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');
    
    /* Global Font Overrides */
    html, body, [class*="css"] {
        font-family: 'Outfit', 'Plus Jakarta Sans', sans-serif;
    }
    
    /* Modern Glassmorphic Metric Cards */
    .dashboard-card {
        background: rgba(255, 255, 255, 0.45);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(229, 231, 235, 0.5);
        border-radius: 16px;
        padding: 20px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.03), 0 2px 4px -1px rgba(0, 0, 0, 0.02);
        margin-bottom: 15px;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .dashboard-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 20px -5px rgba(0, 0, 0, 0.08), 0 8px 8px -5px rgba(0, 0, 0, 0.04);
        border: 1px solid rgba(99, 110, 250, 0.3);
    }
    
    .card-title {
        font-size: 0.85rem;
        font-weight: 600;
        color: #6B7280;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 6px;
    }
    
    .card-value {
        font-size: 2rem;
        font-weight: 800;
        color: #111827;
        line-height: 1.2;
    }
    
    .card-subtitle {
        font-size: 0.75rem;
        color: #9CA3AF;
        margin-top: 4px;
    }
    
    /* Card variants */
    .card-highlight-green { border-left: 5px solid #10B981; }
    .card-highlight-blue { border-left: 5px solid #3B82F6; }
    .card-highlight-indigo { border-left: 5px solid #636EFA; }
    .card-highlight-amber { border-left: 5px solid #F59E0B; }
    
    /* Recommendations Box Styles */
    .rec-item {
        background-color: rgba(255, 255, 255, 0.5);
        padding: 12px 16px;
        border-radius: 10px;
        border: 1px solid rgba(229, 231, 235, 0.6);
        margin-bottom: 8px;
    }
    
    /* Dark Mode Overrides */
    @media (prefers-color-scheme: dark) {
        .dashboard-card {
            background: rgba(30, 41, 59, 0.45);
            border: 1px solid rgba(51, 65, 85, 0.5);
        }
        .dashboard-card:hover {
            border: 1px solid rgba(99, 110, 250, 0.4);
            box-shadow: 0 12px 20px -5px rgba(0, 0, 0, 0.3), 0 8px 8px -5px rgba(0, 0, 0, 0.2);
        }
        .card-title { color: #94A3B8; }
        .card-value { color: #F8FAFC; }
        .card-subtitle { color: #64748B; }
        .rec-item {
            background-color: rgba(15, 23, 42, 0.4);
            border: 1px solid rgba(51, 65, 85, 0.6);
        }
    }
    </style>
    """, unsafe_allow_html=True)

# Data loading functions
@st.cache_data
def get_cached_dataset():
    if os.path.exists("placement_dataset.csv"):
        return pd.read_csv("placement_dataset.csv")
    return None

@st.cache_resource
def get_cached_model():
    if os.path.exists("placement_model.pkl"):
        return joblib.load("placement_model.pkl")
    return None

# Load dataset and model into session state
if 'df' not in st.session_state:
    st.session_state.df = get_cached_dataset()

if 'model_data' not in st.session_state:
    st.session_state.model_data = get_cached_model()

# Maintain shared input states so Predictor and Career Readiness stay in sync
if 'student_inputs' not in st.session_state:
    st.session_state.student_inputs = {
        'CGPA': 8.0,
        'Tenth_Percentage': 85.0,
        'Twelfth_Percentage': 82.0,
        'Active_Backlogs': 0,
        'DSA_Problems': 180,
        'Coding_Assessment_Score': 75.0,
        'LeetCode_Rating': 1450,
        'Internship_Count': 1,
        'Project_Count': 2,
        'Hackathon_Count': 1,
        'Certification_Count': 2,
        'Communication_Score': 7,
        'Teamwork_Score': 8,
        'Leadership_Score': 6,
        'Attendance_Percentage': 85.0,
        'Club_Participation': 1
    }

# Apply global styling
inject_custom_css()

# Define sidebar navigation options
dashboard_page = st.Page("pages/dashboard.py", title="Dashboard", icon="📊", default=True)
predictor_page = st.Page("pages/predictor.py", title="Placement Predictor", icon="🔮")
readiness_page = st.Page("pages/readiness.py", title="Career Readiness Analyzer", icon="📈")
analytics_page = st.Page("pages/analytics.py", title="Dataset Analytics", icon="🔍")

# Build navigation
navigation_menu = st.navigation({
    "Main Menu": [dashboard_page, predictor_page, readiness_page, analytics_page]
})

# Display a footer in the sidebar
st.sidebar.markdown("---")
st.sidebar.markdown(
    "<div style='text-align: center; color: #888888; font-size: 0.8rem;'>"
    "🎓 Student Placement Intelligence<br>"
    "v1.0.0 • DeepMind pair programming"
    "</div>",
    unsafe_allow_html=True
)

# Run navigation
navigation_menu.run()
