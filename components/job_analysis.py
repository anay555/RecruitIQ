import streamlit as st

def render():
    st.title("Job Context Engine")
    st.markdown("RecruitIQ parses the job description semantically before evaluating any candidates.")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.text_area("Job Description Input", value="""India Runs Data & AI Challenge - Hiring a Search/Ranking Specialist.
Requirements:
- 3+ years in Search, NLP, or Recommendation Systems.
- Elasticsearch, Solr, Lucene, or Vector Databases.
- Pune/Noida/Gurugram hybrid preferred.
- Notice period under 60 days.
        """, height=200, disabled=True)
        
    with col2:
        st.markdown("### Parsed Requirements")
        st.metric("Role Type", "Search / Retrieval Engineer")
        st.metric("Experience Range", "3.0 - 12.0 Years")
        st.metric("Location", "Pune / Noida / Gurugram")
        st.metric("Notice Period", "<= 60 Days (Strict)")
        
    st.divider()
    
    st.markdown("### Semantic Knowledge Graph")
    c1, c2, c3 = st.columns(3)
    c1.info("**Required Skills:** Elasticsearch, Solr, Ranking, Vector Retrieval")
    c2.warning("**Preferred Skills:** NLP, Python, Recommendation Systems")
    c3.success("**Key Hiring Signals:** High GitHub Activity, Fast Recruiter Response")
