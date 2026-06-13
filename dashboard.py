import streamlit as st
import pandas as pd
import sqlite3
import io
from app import ask_gemini_for_sql

# 1. Enterprise Page Configuration
st.set_page_config(
    page_title="QueryDash | Enterprise Analytics Engine",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Injecting Corporate Theme CSS (Clean Slate & Corporate Blue)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Executive Deep Slate Background */
    .stApp {
        background-color: #0f172a;
        color: #f1f5f9;
    }
    
    /* Top Corporate Header */
    .header-container {
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 1px solid #334155;
        padding-bottom: 15px;
        margin-bottom: 25px;
    }
    
    .brand-title {
        font-size: 1.8rem !important;
        font-weight: 700;
        color: #f8fafc;
        letter-spacing: -0.03em;
    }
    
    .brand-badge {
        background-color: #1e293b;
        color: #38bdf8;
        padding: 5px 12px;
        border-radius: 6px;
        font-size: 0.8rem;
        font-weight: 600;
        border: 1px solid #334155;
    }
    
    /* Professional Data KPI Cards */
    .corporate-card {
        background: #1e293b;
        border: 1px solid #334155;
        border-radius: 8px;
        padding: 16px 20px;
        margin-bottom: 20px;
    }
    
    .card-label {
        color: #94a3b8;
        font-size: 0.8rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    .card-value {
        color: #f8fafc;
        font-size: 1.4rem;
        font-weight: 600;
        margin-top: 4px;
    }
    
    /* Search Bar Wrapper */
    div[data-baseweb="input"] {
        background: #1e293b !important;
        border: 1px solid #475569 !important;
        border-radius: 8px !important;
        padding: 4px 8px !important;
    }
    
    div[data-baseweb="input"]:focus-within {
        border-color: #2563eb !important;
        box-shadow: 0 0 0 1px #2563eb !important;
    }
    
    input {
        color: #f8fafc !important;
    }
    
    /* Subheadings */
    .panel-header {
        font-size: 1.1rem;
        font-weight: 600;
        color: #cbd5e1;
        margin-top: 20px;
        margin-bottom: 12px;
        letter-spacing: -0.01em;
    }
    
    /* Query Compiler Block Override */
    div.stCodeBlock {
        background-color: #0f172a !important;
        border: 1px solid #334155 !important;
        border-radius: 8px !important;
    }
    
    </style>
""", unsafe_allow_html=True)

# 3. Render Professional Top Navbar
st.markdown("""
    <div class="header-container">
        <div class="brand-title">QueryDash <span style="color: #2563eb; font-weight:400;">| Enterprise Intelligence</span></div>
        <div class="brand-badge">v2.5 Node Active</div>
    </div>
""", unsafe_allow_html=True)

# 4. Systems Status Metrics
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown('<div class="corporate-card"><div class="card-label">Data Pipeline Storage</div><div class="card-value">SQLite (enterprise.db)</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="corporate-card"><div class="card-label">Query Compilation Mode</div><div class="card-value" style="color: #10b981;">Automated Analytics</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown('<div class="corporate-card"><div class="card-label">Response System</div><div class="card-value">Optimized (Low-Latency)</div></div>', unsafe_allow_html=True)

# 5. Executive Search Interface
user_question = st.text_input(
    "", 
    placeholder="Enter business query in plain text... (e.g., 'Show total sales per category' or 'Top selling items')"
)

# 6. Enterprise Data Processing Layer
if user_question:
    st.markdown('<div class="panel-header">Compiled System Query Language (SQL)</div>', unsafe_allow_html=True)
    
    with st.spinner("Processing automated query requests..."):
        # Fetch SQL backend execution parameters
        sql_query = ask_gemini_for_sql(user_question)
        st.code(sql_query, language="sql") 
        
        # Connect to Database for transaction processing
        conn = sqlite3.connect("enterprise.db")
        try:
            df_result = pd.read_sql_query(sql_query, conn)
            
            st.markdown('<div class="panel-header">Analytics & Executive Insights</div>', unsafe_allow_html=True)
            data_col, graph_col = st.columns([1, 1])
            
            with data_col:
                st.markdown("<p style='color: #94a3b8; font-size:0.85rem; margin-bottom:8px; font-weight:500;'>STRUCTURED OUTPUT DATAFRAME</p>", unsafe_allow_html=True)
                st.dataframe(df_result, use_container_width=True)
                
                # Professional Feature: Export data back to CSV for corporate use
                towrite = io.BytesIO()
                df_result.to_csv(towrite, index=False, encoding='utf-8')
                towrite.seek(0)
                st.download_button(
                    label="📥 Export Result to CSV",
                    data=towrite,
                    file_name="querydash_analytics_export.csv",
                    mime="text/csv"
                )
            
            with graph_col:
                st.markdown("<p style='color: #94a3b8; font-size:0.85rem; margin-bottom:8px; font-weight:500;'>AUTOMATED CHART MODEL VISUALIZATION</p>", unsafe_allow_html=True)
                
                if len(df_result.columns) >= 2:
                    numeric_cols = df_result.select_dtypes(include=['number']).columns.tolist()
                    non_numeric_cols = df_result.select_dtypes(exclude=['number']).columns.tolist()
                    
                    if numeric_cols:
                        x_axis = non_numeric_cols[0] if non_numeric_cols else df_result.columns[0]
                        y_axis = numeric_cols[0]
                        
                        chart_data = df_result[[x_axis, y_axis]].dropna()
                        st.bar_chart(chart_data, x=x_axis, y=y_axis, use_container_width=True)
                    else:
                        st.info("System Info: Current query dimensions are non-numerical. Chart cannot map records.")
                else:
                    st.info("System Info: Additional metric boundaries are required to map chart parameters.")
                    
        except Exception as e:
            st.error(f"System Operational Alert: Unable to execute compilation parameter. Details: {e}")
        finally:
            conn.close()

# Secure Enterprise Footer
st.markdown("""
    <div style="text-align: center; color: #475569; font-size: 0.8rem; margin-top: 6rem; border-top: 1px solid #334155; padding-top: 20px;">
        QueryDash Data Platform Cluster • Internal Systems Enterprise Network Licensing Authorized
    </div>
""", unsafe_allow_html=True)