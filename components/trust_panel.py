import streamlit as st
import json
import os
import sys

# Ensure recruiter_trust can be imported
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from recruiter_trust import generate_why_selected, generate_potential_risks, generate_recruiter_summary, calculate_confidence_score

def load_data():
    data_path = os.path.join(os.path.dirname(__file__), '..', 'ui_data.json')
    if os.path.exists(data_path):
        with open(data_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def render():
    st.title("Recruiter Trust Panel")
    st.markdown("Understand exactly **why** a candidate is recommended. No black boxes.")
    
    candidates = load_data()
    if not candidates:
        st.error("Data missing.")
        return
        
    cids = [c['candidate_id'] for c in candidates]
    selected_cid = st.selectbox("Select Candidate", cids)
    
    cand = next(c for c in candidates if c['candidate_id'] == selected_cid)
    features = cand['features']
    
    st.divider()
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Rank", cids.index(selected_cid) + 1)
    col2.metric("Match Score", cand['score_rounded'])
    col3.metric("Confidence Score", f"{cand['confidence']}%")
    
    st.markdown("### Recruiter Summary")
    st.info(generate_recruiter_summary(features))
    
    rcol1, rcol2 = st.columns(2)
    with rcol1:
        st.markdown("#### ✅ Why Selected")
        for r in generate_why_selected(features):
            st.markdown(f"- {r}")
            
    with rcol2:
        st.markdown("#### ⚠️ Potential Risks")
        for r in generate_potential_risks(features):
            st.markdown(f"- {r}")
            
    st.divider()
    st.markdown("### Trust Indicators")
    
    t_col1, t_col2, t_col3, t_col4 = st.columns(4)
    with t_col1:
        st.markdown("**Technical Fit**")
        tech_score = int(min(100, (features['tier'] / 5.0) * 100))
        st.progress(tech_score)
        
    with t_col2:
        st.markdown("**Behavior Signals**")
        behav_score = int(min(100, max(0, features['recruiter_response_rate'] * 100)))
        st.progress(behav_score)
        
    with t_col3:
        st.markdown("**Career Consistency**")
        consist_score = 90 if features['yoe'] > 3 and not features['is_service_only'] else 60
        st.progress(consist_score)
        
    with t_col4:
        st.markdown("**Profile Completeness**")
        completeness = 100 if len(features.get('matched_skills', [])) > 3 else 70
        st.progress(completeness)
