import streamlit as st
import pandas as pd
import numpy as np
import textwrap
from utils.charts import create_gauge_chart

# Ensure model and dataset are loaded
if 'model_data' not in st.session_state or st.session_state.model_data is None:
    st.warning("Model not loaded. Please train model_generator first.")
    st.stop()

model_data = st.session_state.model_data
model = model_data['model']
feature_names = model_data['features']

# Retrieve the shared profile inputs
inputs = st.session_state.student_inputs

# Page layout
st.markdown("<h1 style='text-align: center; margin-bottom: 5px;'>🔮 Placement Probability Predictor</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #6B7280; font-size: 1.15rem; margin-bottom: 30px;'>Enter your academic, technical, experience, and soft skills details to evaluate your placement probability using the trained Machine Learning model.</p>", unsafe_allow_html=True)

# Forms & Inputs Layout
col_left, col_right = st.columns(2)

with col_left:
    # --- ACADEMIC SECTION ---
    with st.container(border=True):
        st.markdown("### 🎓 Academic Information")
        sub_col1, sub_col2 = st.columns(2)
        with sub_col1:
            cgpa = st.slider("CGPA", min_value=5.0, max_value=10.0, value=inputs['CGPA'], step=0.1, key="input_cgpa")
            tenth = st.slider("10th Percentage", min_value=50.0, max_value=100.0, value=inputs['Tenth_Percentage'], step=0.5, key="input_tenth")
        with sub_col2:
            twelfth = st.slider("12th Percentage", min_value=50.0, max_value=100.0, value=inputs['Twelfth_Percentage'], step=0.5, key="input_twelfth")
            backlogs = st.number_input("Active Backlogs", min_value=0, max_value=5, value=inputs['Active_Backlogs'], step=1, key="input_backlogs")
            
    st.markdown("<div style='margin-bottom: 15px;'></div>", unsafe_allow_html=True)
    
    # --- TECHNICAL SKILLS SECTION ---
    with st.container(border=True):
        st.markdown("### 💻 Technical Skills")
        sub_col3, sub_col4 = st.columns(2)
        with sub_col3:
            dsa = st.slider("DSA Problems Solved", min_value=0, max_value=500, value=inputs['DSA_Problems'], step=10, key="input_dsa")
            coding_score = st.slider("Coding Assessment Score (%)", min_value=20.0, max_value=100.0, value=inputs['Coding_Assessment_Score'], step=1.0, key="input_coding_score")
        with sub_col4:
            leetcode = st.slider("LeetCode Rating", min_value=800, max_value=2200, value=inputs['LeetCode_Rating'], step=25, key="input_leetcode")

with col_right:
    # --- EXPERIENCE SECTION ---
    with st.container(border=True):
        st.markdown("### 💼 Practical Experience")
        sub_col5, sub_col6 = st.columns(2)
        with sub_col5:
            internships = st.slider("Internship Count", min_value=0, max_value=4, value=inputs['Internship_Count'], step=1, key="input_internships")
            projects = st.slider("Project Count", min_value=0, max_value=10, value=inputs['Project_Count'], step=1, key="input_projects")
        with sub_col6:
            hackathons = st.slider("Hackathon Count", min_value=0, max_value=8, value=inputs['Hackathon_Count'], step=1, key="input_hackathons")
            certs = st.slider("Certification Count", min_value=0, max_value=15, value=inputs['Certification_Count'], step=1, key="input_certs")
            
    st.markdown("<div style='margin-bottom: 15px;'></div>", unsafe_allow_html=True)

    # --- SOFT SKILLS & ENGAGEMENT SECTION ---
    with st.container(border=True):
        st.markdown("### 🗣️ Soft Skills & Engagement")
        sub_col7, sub_col8 = st.columns(2)
        with sub_col7:
            comm = st.slider("Communication Score", min_value=1, max_value=10, value=inputs['Communication_Score'], step=1, key="input_comm")
            teamwork = st.slider("Teamwork Score", min_value=1, max_value=10, value=inputs['Teamwork_Score'], step=1, key="input_teamwork")
            leadership = st.slider("Leadership Score", min_value=1, max_value=10, value=inputs['Leadership_Score'], step=1, key="input_leadership")
        with sub_col8:
            attendance = st.slider("Attendance Percentage", min_value=60.0, max_value=100.0, value=inputs['Attendance_Percentage'], step=1.0, key="input_attendance")
            club = st.selectbox("Club Participation", options=["No", "Yes"], index=inputs['Club_Participation'], key="input_club")
            club_val = 1 if club == "Yes" else 0

# Synchronize inputs back to session state so other pages update in real-time
st.session_state.student_inputs = {
    'CGPA': cgpa,
    'Tenth_Percentage': tenth,
    'Twelfth_Percentage': twelfth,
    'Active_Backlogs': backlogs,
    'DSA_Problems': dsa,
    'Coding_Assessment_Score': coding_score,
    'LeetCode_Rating': leetcode,
    'Internship_Count': internships,
    'Project_Count': projects,
    'Hackathon_Count': hackathons,
    'Certification_Count': certs,
    'Communication_Score': comm,
    'Teamwork_Score': teamwork,
    'Leadership_Score': leadership,
    'Attendance_Percentage': attendance,
    'Club_Participation': club_val
}

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# Predict placement probability
# Map session state values to exact training feature columns
features_df = pd.DataFrame([{
    'CGPA': cgpa,
    'Tenth_Percentage': tenth,
    'Twelfth_Percentage': twelfth,
    'Active_Backlogs': backlogs,
    'DSA_Problems': dsa,
    'Coding_Assessment_Score': coding_score,
    'LeetCode_Rating': leetcode,
    'Internship_Count': internships,
    'Project_Count': projects,
    'Hackathon_Count': hackathons,
    'Certification_Count': certs,
    'Communication_Score': comm,
    'Teamwork_Score': teamwork,
    'Leadership_Score': leadership,
    'Attendance_Percentage': attendance,
    'Club_Participation': club_val
}])

# Align feature ordering
features_df = features_df[feature_names]

# Run model inference
prob_placed = model.predict_proba(features_df)[0][1] * 100.0

# Define classification band details
if prob_placed < 40.0:
    chance_label = "Low Chance"
    chance_color = "#EF4444" # Red
    chance_desc = "Your current profile has multiple bottlenecks that might restrict interview selections. Consider checking the **Career Readiness Analyzer** tab for a detailed roadmap of recommended improvements."
elif prob_placed < 70.0:
    chance_label = "Moderate Chance"
    chance_color = "#F59E0B" # Amber/Orange
    chance_desc = "You have a decent core profile. Strengthening technical assessment practice and building 1-2 stronger resume projects will significantly elevate your placement outcomes."
else:
    chance_label = "High Chance"
    chance_color = "#10B981" # Emerald Green
    chance_desc = "Excellent standing! Your credentials strongly align with requirements for top-tier hiring roles. Keep practicing coding syntax under speed conditions."

# Output Results Layout
out_col1, out_col2 = st.columns([4, 6])

with out_col1:
    # Plotly Gauge Chart for Probability
    st.plotly_chart(create_gauge_chart(prob_placed, "Placement Probability Chance", color=chance_color), use_container_width=True)

with out_col2:
    st.markdown("<h3 style='margin-top: 15px;'>Placement Assessment Verdict</h3>", unsafe_allow_html=True)
    
    # Custom colored HTML container for outcome
    st.markdown(textwrap.dedent(f"""
    <div style="background-color: rgba(255, 255, 255, 0.45); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); border: 1px solid rgba(229, 231, 235, 0.6); border-radius: 16px; padding: 24px; border-left: 6px solid {chance_color};">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
            <span style="font-size: 1.1rem; font-weight: 600; color: #4B5563;">Status Evaluation</span>
            <span style="background-color: {chance_color}22; color: {chance_color}; font-weight: 700; font-size: 0.9rem; padding: 4px 12px; border-radius: 999px;">
                {chance_label}
            </span>
        </div>
        <div style="font-size: 2.2rem; font-weight: 800; color: #1F2937; margin-bottom: 12px;">
            {prob_placed:.1f}% Chance
        </div>
        <p style="font-size: 0.95rem; line-height: 1.6; color: #4B5563; margin: 0;">
            {chance_desc}
        </p>
    </div>
    """), unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.info("💡 **Pro Tip:** Switch to the **Career Readiness Analyzer** page in the sidebar navigation menu to see a detailed, personalized breakdown of your strengths, weaknesses, and a checklist of improvement tasks!")
