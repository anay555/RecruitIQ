import streamlit as st
import json
import os

def load_data():
    data_path = os.path.join(os.path.dirname(__file__), '..', 'ui_data.json')
    if os.path.exists(data_path):
        with open(data_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def render():
    st.title("Candidate Comparison")
    st.markdown("A/B test top candidates side-by-side to make confident hiring decisions.")
    
    candidates = load_data()
    if not candidates:
        st.error("Data missing.")
        return
        
    cids = [c['candidate_id'] for c in candidates]
    
    colA, colB = st.columns(2)
    cand_a_id = colA.selectbox("Select Candidate A", cids, index=0)
    cand_b_id = colB.selectbox("Select Candidate B", cids, index=1 if len(cids)>1 else 0)
    
    candA = next(c for c in candidates if c['candidate_id'] == cand_a_id)
    candB = next(c for c in candidates if c['candidate_id'] == cand_b_id)
    
    colA.metric("Rank", cids.index(cand_a_id) + 1)
    colB.metric("Rank", cids.index(cand_b_id) + 1)
    
    colA.metric("Match Score", f"{candA['score_rounded']:.4f}")
    colB.metric("Match Score", f"{candB['score_rounded']:.4f}")
    
    colA.metric("Confidence", f"{candA['confidence']}%")
    colB.metric("Confidence", f"{candB['confidence']}%")
    
    colA.metric("Experience (YoE)", f"{candA['features']['yoe']} Years")
    colB.metric("Experience (YoE)", f"{candB['features']['yoe']} Years")
    
    colA.metric("Notice Period", f"{candA['features']['notice_days']} Days")
    colB.metric("Notice Period", f"{candB['features']['notice_days']} Days")
    
    st.divider()
    st.markdown("### 🏆 Verdict")
    
    if candA['score_rounded'] > candB['score_rounded']:
        winner, loser = candA, candB
        w_name, l_name = "Candidate A", "Candidate B"
    else:
        winner, loser = candB, candA
        w_name, l_name = "Candidate B", "Candidate A"
        
    if winner['features']['tier'] > loser['features']['tier']:
        reason = f"{w_name} has a stronger technical tier ({winner['features']['tier']} vs {loser['features']['tier']}), representing deeper semantic experience in Search/Retrieval."
    else:
        reason = f"Both candidates share the same technical tier ({winner['features']['tier']}), but {w_name} possesses stronger logistical or behavioral signals (e.g., lower notice period or better recruiter response rate)."
        
    st.success(f"**Why {w_name} ranks higher:** {reason}")
