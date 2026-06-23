import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import pandas as pd

# Global styling options for consistent look and feel
THEME_FONT = "Outfit, Inter, sans-serif"
COLOR_PRIMARY = "#636EFA"   # Indigo
COLOR_SUCCESS = "#10B981"   # Emerald Green
COLOR_WARNING = "#F59E0B"   # Amber/Orange
COLOR_DANGER = "#EF4444"    # Red
COLOR_MUTED = "#6B7280"     # Slate Gray

def set_transparent_layout(fig, height=350):
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family=THEME_FONT, color="#374151"),
        margin=dict(l=30, r=30, t=50, b=30),
        height=height
    )
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='rgba(229, 231, 235, 0.4)')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='rgba(229, 231, 235, 0.4)')
    return fig

def create_placement_donut(df):
    """
    Renders a donut chart showing placement status distribution.
    """
    counts = df['Placement_Status'].value_counts()
    labels = ["Placed", "Not Placed"]
    values = [counts.get(1, 0), counts.get(0, 0)]
    
    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=.5,
        marker=dict(colors=[COLOR_SUCCESS, COLOR_DANGER]),
        textinfo='percent+label',
        hoverinfo='label+value+percent'
    )])
    
    fig.update_layout(
        title={
            'text': "Student Placement Status Distribution",
            'font': {'size': 18, 'family': THEME_FONT}
        }
    )
    return set_transparent_layout(fig, height=350)

def create_cgpa_distribution(df):
    """
    Renders a histogram of CGPA distribution.
    """
    fig = px.histogram(
        df, 
        x="CGPA", 
        color="Placement_Status",
        color_discrete_map={1: COLOR_SUCCESS, 0: COLOR_DANGER},
        category_orders={"Placement_Status": [1, 0]},
        labels={"Placement_Status": "Placement Status", "CGPA": "CGPA Score"},
        opacity=0.75,
        nbins=25,
        barmode='overlay',
        title="Academic Performance (CGPA) Distribution"
    )
    
    # Customise legend names
    newnames = {'1':'Placed', '0':'Not Placed'}
    fig.for_each_trace(lambda t: t.update(name = newnames[t.name]))
    
    return set_transparent_layout(fig, height=350)

def create_dsa_distribution(df):
    """
    Renders a histogram of DSA problems solved distribution.
    """
    fig = px.histogram(
        df,
        x="DSA_Problems",
        color="Placement_Status",
        color_discrete_map={1: COLOR_SUCCESS, 0: COLOR_DANGER},
        category_orders={"Placement_Status": [1, 0]},
        labels={"Placement_Status": "Placement Status", "DSA_Problems": "DSA Problems Solved"},
        opacity=0.75,
        nbins=30,
        barmode='overlay',
        title="Technical Skill (DSA Solved) Distribution"
    )
    
    newnames = {'1':'Placed', '0':'Not Placed'}
    fig.for_each_trace(lambda t: t.update(name = newnames[t.name]))
    
    return set_transparent_layout(fig, height=350)

def create_cgpa_vs_placement_violin(df):
    """
    Violin plot of CGPA vs Placement Status.
    """
    df_temp = df.copy()
    df_temp['Status'] = df_temp['Placement_Status'].map({1: "Placed", 0: "Not Placed"})
    
    fig = px.violin(
        df_temp, 
        y="CGPA", 
        x="Status", 
        color="Status", 
        box=True, 
        points="all",
        color_discrete_map={"Placed": COLOR_SUCCESS, "Not Placed": COLOR_DANGER},
        labels={"Status": "Placement Status", "CGPA": "CGPA"},
        title="CGPA vs Placement Readiness"
    )
    return set_transparent_layout(fig, height=380)

def create_dsa_vs_placement_scatter(df):
    """
    Scatter plot comparing DSA Problems vs LeetCode Rating colored by Placement Status.
    Take a random sample of 500 points to keep plot readable and highly performant.
    """
    sample_df = df.sample(n=min(500, len(df)), random_state=42).copy()
    sample_df['Status'] = sample_df['Placement_Status'].map({1: "Placed", 0: "Not Placed"})
    
    fig = px.scatter(
        sample_df,
        x="DSA_Problems",
        y="LeetCode_Rating",
        color="Status",
        size="Coding_Assessment_Score",
        hover_data=["CGPA", "Internship_Count"],
        color_discrete_map={"Placed": COLOR_SUCCESS, "Not Placed": COLOR_DANGER},
        labels={
            "DSA_Problems": "DSA Problems Solved",
            "LeetCode_Rating": "LeetCode Rating",
            "Status": "Status",
            "Coding_Assessment_Score": "OA Score"
        },
        title="Technical Profile: DSA Solved vs LeetCode (Bubble Size = OA Score)"
    )
    return set_transparent_layout(fig, height=380)

def create_internship_vs_placement_bar(df):
    """
    Bar chart showing placement rate per internship count.
    """
    # Group by internship count and calculate percentage placed
    grouped = df.groupby('Internship_Count')['Placement_Status'].agg(['count', 'sum']).reset_index()
    grouped['Placed_Percentage'] = (grouped['sum'] / grouped['count']) * 100
    grouped['Placed_Percentage'] = grouped['Placed_Percentage'].round(1)
    
    fig = px.bar(
        grouped,
        x="Internship_Count",
        y="Placed_Percentage",
        text=grouped['Placed_Percentage'].apply(lambda x: f"{x}%"),
        labels={"Internship_Count": "Number of Internships Done", "Placed_Percentage": "Placement Rate (%)"},
        color="Placed_Percentage",
        color_continuous_scale="Viridis",
        title="Internship Exposure vs Placement Rate"
    )
    fig.update_traces(textposition='outside')
    fig.update_layout(coloraxis_showscale=False)
    return set_transparent_layout(fig, height=380)

def create_correlation_heatmap(df):
    """
    Generates a correlation heatmap for numerical attributes.
    """
    corr = df.corr()
    
    fig = go.Figure(data=go.Heatmap(
        z=corr.values,
        x=corr.columns,
        y=corr.columns,
        colorscale='RdBu',
        zmin=-1, zmax=1,
        text=np.round(corr.values, 2),
        texttemplate="%{text}",
        hoverongaps=False
    ))
    
    fig.update_layout(
        title={
            'text': "Feature Correlation Heatmap",
            'font': {'size': 18, 'family': THEME_FONT}
        }
    )
    return set_transparent_layout(fig, height=600)

def create_feature_importance_chart(features, importances):
    """
    Renders feature importance bar chart.
    """
    df_imp = pd.DataFrame({'Feature': features, 'Importance': importances})
    df_imp = df_imp.sort_values(by='Importance', ascending=True)
    
    # Capitalize and format feature names for better readability
    df_imp['Feature'] = df_imp['Feature'].str.replace('_', ' ')
    
    fig = px.bar(
        df_imp,
        x="Importance",
        y="Feature",
        orientation="h",
        color="Importance",
        color_continuous_scale="Viridis",
        labels={"Importance": "Weight Importance Score", "Feature": "Features"},
        title="Machine Learning Model Feature Importance"
    )
    fig.update_layout(coloraxis_showscale=False)
    return set_transparent_layout(fig, height=500)

def create_gauge_chart(value, title, color=COLOR_PRIMARY, val_range=[0, 100]):
    """
    Generates an interactive gauge chart for placement chance or readiness score.
    """
    # Define color ranges
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': title, 'font': {'size': 18, 'color': '#4B5563', 'family': THEME_FONT}},
        gauge={
            'axis': {'range': val_range, 'tickwidth': 1, 'tickcolor': "#4B5563"},
            'bar': {'color': color, 'thickness': 0.85},
            'bgcolor': "rgba(0,0,0,0.05)",
            'borderwidth': 0,
            'steps': [
                {'range': [0, val_range[1]*0.4], 'color': 'rgba(239, 68, 68, 0.08)'},
                {'range': [val_range[1]*0.4, val_range[1]*0.7], 'color': 'rgba(245, 158, 11, 0.08)'},
                {'range': [val_range[1]*0.7, val_range[1]], 'color': 'rgba(16, 185, 129, 0.08)'}
            ]
        }
    ))
    
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font={'color': "#1F2937", 'family': THEME_FONT},
        margin=dict(l=30, r=30, t=50, b=30),
        height=240
    )
    return fig
