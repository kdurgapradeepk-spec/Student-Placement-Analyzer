import streamlit as st
import pandas as pd
import textwrap
from utils.charts import (
    create_placement_donut, 
    create_cgpa_distribution, 
    create_dsa_distribution
)

# App.py applies global styling, but in case subpages are rendered directly, we inject CSS.
if 'df' not in st.session_state or st.session_state.df is None:
    st.warning("Dataset not loaded. Please run dataset_generator.py first.")
    st.stop()

df = st.session_state.df

# Title & Description
st.markdown("<h1 style='text-align: center; margin-bottom: 5px;'>📊 Placement Intelligence Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #6B7280; font-size: 1.15rem; margin-bottom: 30px;'>Explore overall placement performance metrics, key statistics, and data distributions of past student records.</p>", unsafe_allow_html=True)

# 1. Summary Statistics Calculations
total_students = len(df)
placed_rate = (df['Placement_Status'].mean()) * 100
avg_cgpa = df['CGPA'].mean()
avg_dsa = df['DSA_Problems'].mean()
avg_internships = df['Internship_Count'].mean()

# Render Summary Stat Cards in Columns
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown(textwrap.dedent(f"""
    <div class="dashboard-card card-highlight-indigo">
        <div class="card-title">Total Students</div>
        <div class="card-value">{total_students:,}</div>
        <div class="card-subtitle">Synthesized batch size</div>
    </div>
    """), unsafe_allow_html=True)

with col2:
    st.markdown(textwrap.dedent(f"""
    <div class="dashboard-card card-highlight-green">
        <div class="card-title">Placement Rate</div>
        <div class="card-value">{placed_rate:.1f}%</div>
        <div class="card-subtitle">Successfully placed</div>
    </div>
    """), unsafe_allow_html=True)

with col3:
    st.markdown(textwrap.dedent(f"""
    <div class="dashboard-card card-highlight-blue">
        <div class="card-title">Average CGPA</div>
        <div class="card-value">{avg_cgpa:.2f}</div>
        <div class="card-subtitle">Scale of 5.0 - 10.0</div>
    </div>
    """), unsafe_allow_html=True)

with col4:
    st.markdown(textwrap.dedent(f"""
    <div class="dashboard-card card-highlight-amber">
        <div class="card-title">Avg DSA Solved</div>
        <div class="card-value">{avg_dsa:.0f}</div>
        <div class="card-subtitle">Coding problems solved</div>
    </div>
    """), unsafe_allow_html=True)

with col5:
    st.markdown(textwrap.dedent(f"""
    <div class="dashboard-card card-highlight-indigo">
        <div class="card-title">Avg Internships</div>
        <div class="card-value">{avg_internships:.1f}</div>
        <div class="card-subtitle">Industrial projects</div>
    </div>
    """), unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# 2. Main Dashboard Layout: Full Width Charts
st.markdown("### 📈 Student Distribution Charts")

# Nested columns for two side-by-side charts
chart_col1, chart_col2 = st.columns(2)
with chart_col1:
    st.plotly_chart(create_placement_donut(df), use_container_width=True)
with chart_col2:
    st.plotly_chart(create_cgpa_distribution(df), use_container_width=True)
    
st.plotly_chart(create_dsa_distribution(df), use_container_width=True)
