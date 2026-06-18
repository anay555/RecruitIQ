import streamlit as st
import json
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from feature_engineering import extract_features
from recruiter_trust import (
    generate_why_selected, 
    generate_potential_risks, 
    calculate_confidence_score, 
    generate_recruiter_summary,
    explain_rejection
)

def render_dashboard():
    st.set_page_config(page_title="RecruitIQ Dashboard", layout="wide")
    
    st.title("RecruitIQ - Candidate Explainability Dashboard")
    st.markdown("### Top-100 Ranked Candidates")
    
    # Mock candidate data for demo
    mock_features_1 = {
        'candidate_id': 'CAND_0012345',
        'tier': 4,
        'yoe': 8.5,
        'notice_days': 30,
        'recruiter_response_rate': 0.85,
        'days_since_active': 12,
        'is_preferred_loc': True,
        'github_activity': 120,
        'matched_skills': ['Elasticsearch', 'Python', 'Ranking']
    }
    score_1 = 401.1234
    
    mock_features_rejected = {
        'candidate_id': 'CAND_0099999',
        'tier': 2,
        'yoe': 5.0,
        'notice_days': 90,
        'recruiter_response_rate': 0.2,
        'days_since_active': 200,
        'is_preferred_loc': False,
        'github_activity': 10,
        'matched_skills': ['Python', 'SQL']
    }
    
    st.divider()
    
    col1, col2, col3, col4 = st.columns([1, 2, 2, 6])
    col1.metric("Rank", "1")
    col2.metric("Candidate ID", mock_features_1['candidate_id'])
    col3.metric("Match Score", f"{score_1:.2f}")
    
    conf_score = calculate_confidence_score(mock_features_1)
    col4.metric("Confidence Score", f"{conf_score}%", "High Fit")
    
    st.markdown("#### Recruiter Summary")
    st.info(generate_recruiter_summary(mock_features_1))
    
    rc1, rc2 = st.columns(2)
    
    with rc1:
        st.markdown("#### ✅ Why Selected")
        reasons = generate_why_selected(mock_features_1)
        for r in reasons:
            st.markdown(f"- {r}")
            
    with rc2:
        st.markdown("#### ⚠️ Potential Risks")
        risks = generate_potential_risks(mock_features_1)
        for r in risks:
            st.markdown(f"- {r}")
            
    st.divider()
    
    st.markdown("### Why Not Selected Analysis")
    st.warning(f"Evaluating non-selected candidate: {mock_features_rejected['candidate_id']}")
    
    rejection_reasons = explain_rejection(mock_features_rejected)
    for r in rejection_reasons:
        st.markdown(f"- ❌ {r}")

if __name__ == "__main__":
    render_dashboard()
