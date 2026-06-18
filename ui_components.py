import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import streamlit as st

def render_trust_radar(features):
    categories = ['Technical Fit', 'Responsiveness', 'GitHub/Open Source', 'Location Match', 'Notice Period']
    
    tech_score = (features['tier'] / 5.0) * 100
    resp_score = features['recruiter_response_rate'] * 100
    gh_score = min(100, features['github_activity'] if features['github_activity'] > 0 else 0)
    loc_score = 100 if features['is_preferred_loc'] else (70 if features['willing_to_relocate'] else 0)
    
    notice = features['notice_days']
    if notice <= 30: notice_score = 100
    elif notice <= 60: notice_score = 80
    elif notice <= 90: notice_score = 50
    else: notice_score = 20
        
    values = [tech_score, resp_score, gh_score, loc_score, notice_score]
    
    fig = go.Figure(data=go.Scatterpolar(
      r=values + [values[0]],
      theta=categories + [categories[0]],
      fill='toself',
      line_color='#2e7bcf'
    ))
    
    fig.update_layout(
      polar=dict(
        radialaxis=dict(
          visible=True,
          range=[0, 100],
          gridcolor='#334155'
        ),
        bgcolor='#0F172A'
      ),
      showlegend=False,
      margin=dict(l=20, r=20, t=20, b=20),
      height=300,
      paper_bgcolor='rgba(0,0,0,0)',
      plot_bgcolor='rgba(0,0,0,0)',
      font=dict(color='#F8FAFC')
    )
    
    st.plotly_chart(fig, use_container_width=True)

def render_career_timeline(career_history):
    if not career_history:
        st.info("No career history available.")
        return
        
    # convert to dataframe for timeline
    df_data = []
    import datetime
    
    for entry in career_history:
        start = entry.get('start_date')
        end = entry.get('end_date')
        title = entry.get('job_title', 'Unknown Title')
        company = entry.get('company', 'Unknown Company')
        
        try:
            if not start: continue
            
            s_parts = start.split('-')
            if len(s_parts) == 2:
                start_dt = datetime.datetime(int(s_parts[0]), int(s_parts[1]), 1)
            else:
                start_dt = datetime.datetime(int(s_parts[0]), 1, 1)
                
            if not end or end.lower() == 'present':
                end_dt = datetime.datetime.now()
            else:
                e_parts = end.split('-')
                if len(e_parts) == 2:
                    end_dt = datetime.datetime(int(e_parts[0]), int(e_parts[1]), 1)
                else:
                    end_dt = datetime.datetime(int(e_parts[0]), 1, 1)
                    
            df_data.append({
                'Task': company,
                'Start': start_dt,
                'Finish': end_dt,
                'Role': title
            })
        except:
            continue
            
    if not df_data:
        st.info("Could not parse career dates for timeline.")
        return
        
    df = pd.DataFrame(df_data)
    fig = px.timeline(df, x_start="Start", x_end="Finish", y="Task", color="Role", hover_name="Role")
    fig.update_yaxes(autorange="reversed") 
    fig.update_layout(
      height=300, 
      margin=dict(l=0, r=0, t=0, b=0),
      paper_bgcolor='rgba(0,0,0,0)',
      plot_bgcolor='rgba(0,0,0,0)',
      font=dict(color='#F8FAFC'),
      xaxis=dict(gridcolor='#334155'),
      yaxis=dict(gridcolor='#334155')
    )
    st.plotly_chart(fig, use_container_width=True)
