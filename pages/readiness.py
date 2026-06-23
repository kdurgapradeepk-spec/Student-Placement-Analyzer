import streamlit as st
import textwrap
from utils.scoring import calculate_readiness_score
from utils.recommendations import analyze_student_profile
from utils.charts import create_gauge_chart

# Ensure inputs are loaded
if 'student_inputs' not in st.session_state:
    st.warning("Inputs not initialized. Please visit the dashboard first.")
    st.stop()

inputs = st.session_state.student_inputs

# Calculate readiness score and analytics
readiness = calculate_readiness_score(
    cgpa=inputs['CGPA'],
    dsa_problems=inputs['DSA_Problems'],
    coding_score=inputs['Coding_Assessment_Score'],
    internship_count=inputs['Internship_Count'],
    project_count=inputs['Project_Count'],
    communication_score=inputs['Communication_Score'],
    certification_count=inputs['Certification_Count']
)

score_val = readiness['score']
category = readiness['category']
color_code = readiness['color']
cat_desc = readiness['description']

# Extract strengths, weaknesses, recommendations
strengths, weaknesses, recommendations = analyze_student_profile(inputs)

# Page Layout
st.markdown("<h1 style='text-align: center; margin-bottom: 5px;'>📈 Career Readiness Analyzer</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #6B7280; font-size: 1.15rem; margin-bottom: 30px;'>A granular multi-dimensional analysis of your profile, highlighting academic readiness, technical capabilities, gaps, and specific tasks to optimize your career path.</p>", unsafe_allow_html=True)

# 1. Gauge & Score card Row
gauge_col, card_col = st.columns([4, 6])

with gauge_col:
    # Circular Gauge
    st.plotly_chart(create_gauge_chart(score_val, "Career Readiness Score", color=color_code), use_container_width=True)

with card_col:
    st.markdown("<h3 style='margin-top: 15px;'>Profile standing evaluation</h3>", unsafe_allow_html=True)
    
    # Custom HTML Container for score card
    st.markdown(textwrap.dedent(f"""
    <div style="background-color: rgba(255, 255, 255, 0.45); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); border: 1px solid rgba(229, 231, 235, 0.6); border-radius: 16px; padding: 20px; border-left: 6px solid {color_code}; margin-bottom: 15px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
            <span style="font-size: 1rem; font-weight: 600; color: #4B5563;">Readiness Tier</span>
            <span style="background-color: {color_code}22; color: {color_code}; font-weight: 700; font-size: 0.95rem; padding: 4px 14px; border-radius: 999px;">
                {category}
            </span>
        </div>
        <div style="font-size: 2.3rem; font-weight: 800; color: #1F2937; margin-bottom: 8px;">
            {score_val:.0f} / 100
        </div>
        <p style="font-size: 0.95rem; line-height: 1.6; color: #4B5563; margin: 0;">
            {cat_desc}
        </p>
    </div>
    """), unsafe_allow_html=True)
    
    # Render progress bar
    st.progress(int(score_val))

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# 2. Strengths vs Weaknesses Row
strength_col, weakness_col = st.columns(2)

with strength_col:
    st.markdown("### 🌟 Profile Strengths")
    
    # Create HTML list of strengths with custom green badge/borders
    strengths_html = ""
    for s in strengths:
        strengths_html += f"""
        <div style="background-color: rgba(16, 185, 129, 0.05); border: 1px solid rgba(16, 185, 129, 0.15); border-left: 4px solid #10B981; border-radius: 8px; padding: 12px 16px; margin-bottom: 10px; font-weight: 500; color: #047857; font-size: 0.95rem;">
            ✅ {s}
        </div>
        """
    st.markdown(strengths_html, unsafe_allow_html=True)

with weakness_col:
    st.markdown("### ⚠️ Areas for Improvement")
    
    # Create HTML list of weaknesses with custom red/orange warnings
    weaknesses_html = ""
    for w in weaknesses:
        # Determine warning accent color
        color_w = "#EF4444" if ("Backlog" in w or "Low" in w) else "#F59E0B"
        bg_w = "rgba(239, 68, 68, 0.05)" if color_w == "#EF4444" else "rgba(245, 158, 11, 0.05)"
        border_w = "rgba(239, 68, 68, 0.15)" if color_w == "#EF4444" else "rgba(245, 158, 11, 0.15)"
        
        weaknesses_html += f"""
        <div style="background-color: {bg_w}; border: 1px solid {border_w}; border-left: 4px solid {color_w}; border-radius: 8px; padding: 12px 16px; margin-bottom: 10px; font-weight: 500; color: {'#B91C1C' if color_w == '#EF4444' else '#B45309'}; font-size: 0.95rem;">
            🔍 {w}
        </div>
        """
    st.markdown(weaknesses_html, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# 3. Recommendations Row
st.markdown("### 💡 Actionable Improvement Roadmap")
st.markdown("<p style='color: #6B7280; font-size: 0.95rem; margin-top:-10px; margin-bottom: 20px;'>The following recommendations are computed dynamically in real-time. Follow this roadmap step-by-step to maximize your evaluation readiness.</p>", unsafe_allow_html=True)

# Render recommendations
for rec in recommendations:
    st.markdown(textwrap.dedent(f"""
    <div style="background-color: rgba(255, 255, 255, 0.45); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); border: 1px solid rgba(229, 231, 235, 0.6); border-radius: 12px; padding: 16px; margin-bottom: 12px;">
        <span style="font-size: 1.05rem; line-height: 1.6; color: #374151;">{rec}</span>
    </div>
    """), unsafe_allow_html=True)
