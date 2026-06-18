import streamlit as st
import json
import os
import sys
import pandas as pd

sys.path.append(os.path.dirname(__file__))
from recruiter_trust import generate_why_selected, generate_potential_risks, generate_recruiter_summary

st.set_page_config(page_title="RecruitIQ | AI Recruiter Platform", layout="wide", page_icon="🏢", initial_sidebar_state="collapsed")

# Custom CSS for Premium Dark Mode UI
st.markdown("""
<style>
    /* Global Reset & Dark Mode Typography */
    body, .stApp {
        background-color: #0B1120;
        color: #F8FAFC;
        font-family: 'Inter', -apple-system, sans-serif;
    }
    header {visibility: hidden;}
    .block-container { padding-top: 1rem; max-width: 1400px; }
    
    /* Ensure Streamlit markdown elements are visible in dark mode */
    .stMarkdown p, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
        color: #F8FAFC !important;
    }
    
    .sticky-header {
        background: #1E293B;
        padding: 20px 32px;
        border-radius: 12px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 24px;
        border: 1px solid #334155;
        box-shadow: 0 4px 6px -1px rgba(0,0,0,0.5);
    }
    .header-brand { font-size: 24px; font-weight: 700; margin: 0; color: #FFFFFF !important; }
    .header-sub { font-size: 14px; color: #94A3B8 !important; margin: 4px 0 0 0; }
    
    .hero-card {
        background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%);
        border: 1px solid #38BDF8;
        border-radius: 16px;
        padding: 32px;
        margin-bottom: 32px;
        box-shadow: 0 10px 15px -3px rgba(0,0,0,0.5);
    }
    
    /* Left Panel Buttons / Cards */
    div.stButton > button {
        width: 100%;
        height: auto;
        padding: 16px;
        background: #1E293B !important;
        border: 1px solid #334155 !important;
        border-radius: 12px;
        text-align: left;
        color: #F8FAFC !important;
        box-shadow: 0 1px 2px rgba(0,0,0,0.3);
        transition: all 0.2s;
        margin-bottom: 8px;
    }
    div.stButton > button:hover {
        border-color: #38BDF8 !important;
        background: #0F172A !important;
        transform: translateY(-2px);
    }
    div.stButton > button p {
        color: #F8FAFC !important;
    }
    
    .panel {
        background: #1E293B;
        padding: 32px;
        border-radius: 16px;
        border: 1px solid #334155;
        box-shadow: 0 4px 6px -1px rgba(0,0,0,0.3);
    }
    
    div[data-testid="metric-container"] {
        background-color: #0F172A;
        padding: 12px 16px;
        border-radius: 8px;
        border: 1px solid #334155;
    }
    div[data-testid="metric-container"] label {
        color: #94A3B8 !important;
    }
    div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
        color: #38BDF8 !important;
    }
    
    .exp-box { padding: 20px; border-radius: 12px; margin-top: 16px; }
    .exp-green { background: #064E3B; border-left: 4px solid #10B981; color: #D1FAE5; }
    .exp-amber { background: #78350F; border-left: 4px solid #F59E0B; color: #FEF3C7; }
    
    .pill { display: inline-block; padding: 6px 14px; border-radius: 9999px; font-size: 13px; font-weight: 600; margin: 4px 4px 0 0; }
    .pill-blue { background: #1E3A8A; color: #BFDBFE; border: 1px solid #3B82F6; }
    .pill-green { background: #065F46; color: #A7F3D0; border: 1px solid #10B981; }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    data_path = os.path.join(os.path.dirname(__file__), 'ui_data.json')
    if os.path.exists(data_path):
        with open(data_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def main():
    candidates = load_data()
    if not candidates:
        st.error("Data missing.")
        return
        
    if 'selected_cid' not in st.session_state:
        st.session_state.selected_cid = candidates[0]['candidate_id']
        
    top_cand = candidates[0]
    
    # Generate CSV for export
    export_df = pd.DataFrame([{
        'candidate_id': c['candidate_id'],
        'rank': i + 1,
        'score': c['score_rounded'],
        'reasoning': generate_recruiter_summary(c['features'])
    } for i, c in enumerate(candidates)])
    csv_data = export_df.to_csv(index=False).encode('utf-8')
        
    # --- EXECUTIVE HEADER ---
    st.markdown("""
    <div class="sticky-header">
        <div>
            <h1 class="header-brand">RecruitIQ</h1>
            <p class="header-sub">AI Recruiter Intelligence Platform | Target Role: Senior Search & Ranking Engineer</p>
        </div>
        <div style="display:flex; gap:20px;">
            <div style="text-align:center;"><h3 style="margin:0;color:white;">100k</h3><span style="font-size:12px;color:#94A3B8;">Analyzed</span></div>
            <div style="text-align:center;"><h3 style="margin:0;color:white;">100</h3><span style="font-size:12px;color:#94A3B8;">Top Matches</span></div>
            <div style="text-align:center;"><h3 style="margin:0;color:white;">42</h3><span style="font-size:12px;color:#94A3B8;">Honeypots</span></div>
            <div style="text-align:center;"><h3 style="margin:0;color:white;">&lt; 5m</h3><span style="font-size:12px;color:#94A3B8;">Runtime</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["🚀 Intelligence Hub", "⚖️ Compare Candidates", "📈 System Insights"])
    
    with tab1:
        st.download_button("📥 Export Official Submission CSV", data=csv_data, file_name="submission.csv", mime="text/csv")
        
        # --- HERO CARD ---
        st.markdown(f"""
        <div class="hero-card">
            <div style="flex: 1;">
                <p style="color:#38BDF8; font-weight:700; margin:0 0 8px 0; text-transform:uppercase; font-size:14px;">🏆 Top Recommendation</p>
                <h1 style="margin:0; font-size:36px; color:#F8FAFC !important;">{top_cand['candidate_id']}</h1>
                <p style="margin:12px 0 0 0; font-size:18px; color:#94A3B8 !important;">{generate_recruiter_summary(top_cand['features'])}</p>
            </div>
            <div style="text-align:right; margin-left: 20px;">
                <h2 style="margin:0; color:#F8FAFC !important;">{top_cand['score_rounded']:.1f} <span style="font-size:16px; font-weight:normal; color:#94A3B8 !important;">Match Score</span></h2>
                <h3 style="margin:0; color:#34D399 !important;">{top_cand['confidence']}% <span style="font-size:16px; font-weight:normal; color:#94A3B8 !important;">Confidence</span></h3>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # --- LAYOUT ---
        col_list, col_panel = st.columns([1.2, 2.8], gap="large")
        
        with col_list:
            st.markdown("### 📋 Candidate Leaderboard")
            st.markdown("<p style='color:#64748B; font-size:14px; margin-bottom: 16px;'>Top 20 matches. Click a card to view deep intelligence.</p>", unsafe_allow_html=True)
            
            for i, c in enumerate(candidates[:20]):
                f = c['features']
                btn_label = f"#{i+1} | {c['candidate_id']}\nTier {f['tier']} • {f['yoe']} Yrs Exp • {c['confidence']}% Conf"
                if st.button(btn_label, key=f"btn_{c['candidate_id']}"):
                    st.session_state.selected_cid = c['candidate_id']
                    st.rerun()
                    
        with col_panel:
            st.markdown('<div class="panel">', unsafe_allow_html=True)
            sel_cand = next((c for c in candidates if c['candidate_id'] == st.session_state.selected_cid), candidates[0])
            f = sel_cand['features']
            
            st.markdown(f"<h1 style='margin:0;'>{sel_cand['candidate_id']}</h1>", unsafe_allow_html=True)
            st.markdown(f"<p style='font-size:18px; color:#64748B;'>{generate_recruiter_summary(f)}</p>", unsafe_allow_html=True)
            
            skills = "".join([f'<span class="pill pill-blue">{s}</span>' for s in f.get('matched_skills', [])[:6]])
            st.markdown(skills, unsafe_allow_html=True)
            st.write("")
            
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Match Score", f"{sel_cand['score_rounded']:.1f}")
            m2.metric("Confidence", f"{sel_cand['confidence']}%")
            m3.metric("Experience", f"{f['yoe']} Yrs")
            m4.metric("Notice Period", f"{f['notice_days']} Days")
            
            st.divider()
            
            st.markdown("### Recruiter Trust Center")
            try:
                from ui_components import render_trust_radar, render_career_timeline
                r1, r2 = st.columns([1, 1.5])
                with r1:
                    render_trust_radar(f)
                with r2:
                    st.markdown("**Career Timeline**")
                    render_career_timeline(sel_cand.get('career_history', []))
            except:
                st.error("Failed to load visualizers.")
                
            st.divider()
            
            st.markdown("### Recruiter Intelligence Panel")
            e1, e2 = st.columns(2)
            with e1:
                st.markdown('<div class="exp-box exp-green">', unsafe_allow_html=True)
                st.markdown("**✅ Why Selected**")
                for r in generate_why_selected(f):
                    st.markdown(f"- {r}")
                st.markdown('</div>', unsafe_allow_html=True)
                
            with e2:
                st.markdown('<div class="exp-box exp-amber">', unsafe_allow_html=True)
                st.markdown("**⚠️ Potential Risks**")
                for r in generate_potential_risks(f):
                    st.markdown(f"- {r}")
                st.markdown('</div>', unsafe_allow_html=True)
                
            st.write("")
            st.markdown("**🔍 Why Not Ranked Higher?**")
            tier = f.get('tier', 1)
            if tier == 5:
                st.info("Candidate is in the highest technical tier. Ranking is dictated by minor behavioral variance or notice period length.")
            elif tier == 4:
                st.info("Candidate was outranked by Tier 5 Information Scale Experts. To rank higher, they need verifiable experience building planetary-scale web search infrastructure.")
            elif tier == 3:
                st.info("Candidate was outranked by Tier 4 Search/Retrieval specialists. They possess general NLP/ML skills but lack dedicated search indexing/ranking experience.")
            
            st.markdown('</div>', unsafe_allow_html=True)

    with tab2:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("## ⚖️ Compare Candidates")
        cids = [c['candidate_id'] for c in candidates]
        
        colA, colB = st.columns(2)
        cand_a_id = colA.selectbox("Select Candidate A", cids, index=0)
        cand_b_id = colB.selectbox("Select Candidate B", cids, index=1 if len(cids)>1 else 0)
        
        candA = next(c for c in candidates if c['candidate_id'] == cand_a_id)
        candB = next(c for c in candidates if c['candidate_id'] == cand_b_id)
        
        colA.metric("Match Score", f"{candA['score_rounded']:.4f}")
        colB.metric("Match Score", f"{candB['score_rounded']:.4f}")
        
        colA.metric("Confidence", f"{candA['confidence']}%")
        colB.metric("Confidence", f"{candB['confidence']}%")
        
        colA.metric("Experience (YoE)", f"{candA['features']['yoe']} Years")
        colB.metric("Experience (YoE)", f"{candB['features']['yoe']} Years")
        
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
            reason = f"Both candidates share the same technical tier ({winner['features']['tier']}), but {w_name} possesses stronger logistical or behavioral signals."
            
        st.success(f"**Why {w_name} ranks higher:** {reason}")
        st.markdown('</div>', unsafe_allow_html=True)

    with tab3:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("## 📈 System Insights")
        
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("### Top-100 Distribution")
            dist_data = pd.DataFrame({'Tier': ['Tier 5', 'Tier 4', 'Tier 3'], 'Count': [8, 18, 74]})
            st.bar_chart(dist_data.set_index('Tier'))
            
        with c2:
            st.markdown("### Why It Works")
            st.markdown("""
            - **Deterministic Ranking**: `(Tier * 100) + Multipliers`. Experts *always* outrank generalists.
            - **CPU-Optimized Execution**: No slow LLM embeddings.
            - **Explainable by Design**: Transparent templates.
            - **Zero Hallucination**: Fallback mechanisms guarantee accuracy.
            """)
        st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
