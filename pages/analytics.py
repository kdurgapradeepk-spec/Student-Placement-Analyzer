import streamlit as st
import pandas as pd
import textwrap
from utils.charts import (
    create_placement_donut,
    create_cgpa_vs_placement_violin,
    create_dsa_vs_placement_scatter,
    create_internship_vs_placement_bar,
    create_correlation_heatmap,
    create_feature_importance_chart
)

# Verify dataset & model
if 'df' not in st.session_state or st.session_state.df is None:
    st.warning("Dataset not loaded. Please run dataset_generator.py first.")
    st.stop()

if 'model_data' not in st.session_state or st.session_state.model_data is None:
    st.warning("Model not loaded. Please train model_generator first.")
    st.stop()

df = st.session_state.df
model_data = st.session_state.model_data
model = model_data['model']
features = model_data['features']
importances = model.feature_importances_

st.markdown("<h1 style='text-align: center; margin-bottom: 5px;'>🔍 Exploratory Dataset Analytics</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #6B7280; font-size: 1.15rem; margin-bottom: 30px;'>Dive into detailed bivariate graphs, explore mathematical feature correlations, and review model-identified patterns.</p>", unsafe_allow_html=True)

# 1. Dataset Overview Panel
overview_col1, overview_col2 = st.columns([6, 4])

with overview_col1:
    st.markdown("### 📊 Dataset Overview")
    
    # Calculate stats
    num_records = len(df)
    num_features = len(df.columns) - 1 # excluding target Placement_Status
    missing_vals = df.isnull().sum().sum()
    
    # Create HTML grid of overview cards
    st.markdown(textwrap.dedent(f"""
    <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 15px;">
        <div class="dashboard-card" style="margin-bottom: 0;">
            <div class="card-title">Records</div>
            <div class="card-value" style="font-size: 1.6rem;">{num_records:,}</div>
            <div class="card-subtitle">Row count</div>
        </div>
        <div class="dashboard-card" style="margin-bottom: 0;">
            <div class="card-title">Features</div>
            <div class="card-value" style="font-size: 1.6rem;">{num_features}</div>
            <div class="card-subtitle">Input columns</div>
        </div>
        <div class="dashboard-card" style="margin-bottom: 0;">
            <div class="card-title">Missing Cells</div>
            <div class="card-value" style="font-size: 1.6rem; color: {'#10B981' if missing_vals == 0 else '#EF4444'};">{missing_vals}</div>
            <div class="card-subtitle">Null values</div>
        </div>
    </div>
    """), unsafe_allow_html=True)

with overview_col2:
    st.markdown("### 🤖 Trained Model Summary")
    
    # We check the model parameter type and print some metadata
    st.markdown(textwrap.dedent(f"""
    <div class="dashboard-card card-highlight-indigo" style="margin-bottom: 0; padding: 18px;">
        <div style="font-size: 0.95rem; line-height: 1.6;">
            <b>Algorithm:</b> Random Forest Classifier<br>
            <b>Parameters:</b> n_estimators=100, max_depth=10<br>
            <b>Status:</b> Trained & Active (placement_model.pkl)<br>
            <b>Feature set size:</b> {len(features)} attributes
        </div>
    </div>
    """), unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# 2. Charts Layout (Side-by-Side Plots)
st.markdown("### 📊 Distribution & Comparative Charts")

chart_row1_col1, chart_row1_col2 = st.columns(2)
with chart_row1_col1:
    st.plotly_chart(create_placement_donut(df), use_container_width=True)
with chart_row1_col2:
    st.plotly_chart(create_internship_vs_placement_bar(df), use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

chart_row2_col1, chart_row2_col2 = st.columns(2)
with chart_row2_col1:
    st.plotly_chart(create_cgpa_vs_placement_violin(df), use_container_width=True)
with chart_row2_col2:
    st.plotly_chart(create_dsa_vs_placement_scatter(df), use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# 3. Correlation & Feature Importances Row
st.markdown("### 🧠 Feature Insights & Importance Analysis")

chart_row3_col1, chart_row3_col2 = st.columns([6, 4])
with chart_row3_col1:
    st.plotly_chart(create_correlation_heatmap(df), use_container_width=True)
with chart_row3_col2:
    st.plotly_chart(create_feature_importance_chart(features, importances), use_container_width=True)
