import streamlit as st
import json
import pandas as pd
import os

def load_data():
    data_path = os.path.join(os.path.dirname(__file__), '..', 'ui_data.json')
    if os.path.exists(data_path):
        with open(data_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def render():
    st.title("Candidate Ranking Dashboard")
    st.markdown("Your optimized shortlist of Top-100 candidates based on technical fit, behavior, and logistics.")
    
    candidates = load_data()
    if not candidates:
        st.error("No candidate data found. Please run generate_ui_data.py first.")
        return
        
    df = pd.DataFrame([{
        'Rank': i+1,
        'Candidate ID': c['candidate_id'],
        'Final Score': c['score_rounded'],
        'Confidence Score': c['confidence'],
        'Experience (YoE)': c['features']['yoe'],
        'Notice Period (Days)': c['features']['notice_days'],
        'Location Status': 'Preferred' if c['features']['is_preferred_loc'] else ('Relocate' if c['features']['willing_to_relocate'] else 'Other')
    } for i, c in enumerate(candidates)])
    
    col1, col2, col3, col4 = st.columns(4)
    min_exp = col1.slider("Min Experience", 3.0, 12.0, 3.0)
    max_notice = col2.slider("Max Notice Days", 0, 90, 90)
    min_conf = col3.slider("Min Confidence Score", 0, 100, 50)
    loc_filter = col4.selectbox("Location", ["All", "Preferred", "Relocate"])
    
    filtered_df = df[
        (df['Experience (YoE)'] >= min_exp) & 
        (df['Notice Period (Days)'] <= max_notice) & 
        (df['Confidence Score'] >= min_conf)
    ]
    if loc_filter != "All":
        filtered_df = filtered_df[filtered_df['Location Status'] == loc_filter]
        
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
    
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download submission.csv",
        data=csv,
        file_name="submission.csv",
        mime="text/csv"
    )
