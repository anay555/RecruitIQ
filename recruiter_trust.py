def generate_why_selected(features):
    reasons = []
    
    if features.get('tier', 0) >= 4:
        reasons.append("Strong search, ranking, and retrieval systems experience")
    elif features.get('tier', 0) == 3:
        reasons.append("Relevant NLP and machine learning engineering background")
        
    if features.get('notice_days', 90) <= 30:
        reasons.append("Suitable notice period (<= 30 days)")
        
    if features.get('recruiter_response_rate', 0) >= 0.8:
        reasons.append("High behavioral engagement and recruiter responsiveness")
        
    if features.get('is_preferred_loc', False):
        reasons.append("Ideal location fit (Pune/Noida/Gurugram)")
    elif features.get('willing_to_relocate', False):
        reasons.append("Willing to relocate to target offices")
        
    if features.get('github_activity', 0) > 50:
        reasons.append("High open-source/GitHub engagement")
        
    if not reasons:
        reasons.append("Strong semantic match with job requirements")
        
    return reasons

def generate_potential_risks(features):
    risks = []
    
    if features.get('tier', 0) == 3:
        risks.append("Limited production-scale retrieval/search exposure (Needs upskilling)")
        
    if features.get('notice_days', 0) >= 90:
        risks.append("Long notice period (90+ days)")
        
    if not features.get('is_preferred_loc', True) and not features.get('willing_to_relocate', True):
        risks.append("Location mismatch (Requires remote or exception)")
        
    if features.get('recruiter_response_rate', 1.0) < 0.4:
        risks.append("Historically low recruiter response rate")
        
    if features.get('days_since_active', 0) > 180:
        risks.append("Candidate has not been active on platform recently (>6 months)")
        
    if features.get('yoe', 0) < 4:
        risks.append("On the lower end of experience spectrum")
        
    if not risks:
        risks.append("No major risks identified")
        
    return risks

def calculate_confidence_score(features):
    # Base confidence heavily weighted by Tier
    tier = features.get('tier', 1)
    if tier == 5:
        base = 90
    elif tier == 4:
        base = 80
    elif tier == 3:
        base = 65
    elif tier == 2:
        base = 40
    else:
        base = 20
        
    # Signals
    active_bonus = max(0, (1.0 - (features.get('days_since_active', 365) / 365.0)) * 5)
    response_bonus = features.get('recruiter_response_rate', 0.5) * 5
    
    # Penalties/Bonuses
    notice_penalty = -5 if features.get('notice_days', 0) > 60 else 0
    loc_bonus = 5 if features.get('is_preferred_loc', False) else 0
    
    total = base + active_bonus + response_bonus + notice_penalty + loc_bonus
    
    return min(100.0, max(0.0, round(total, 1)))

def generate_recruiter_summary(features):
    tier = features.get('tier', 1)
    conf = calculate_confidence_score(features)
    
    role = "Senior Search Engineer" if tier >= 4 else "NLP/ML Engineer"
    
    # pick 2 relevant skills
    all_skills = [s.lower() for s in features.get('matched_skills', [])]
    core_skills = []
    if 'elasticsearch' in all_skills or 'solr' in all_skills:
        core_skills.append("Elasticsearch/Solr")
    if 'python' in all_skills:
        core_skills.append("Python")
    if 'nlp' in all_skills or 'bert' in all_skills:
        core_skills.append("NLP")
        
    skill_str = ", ".join(core_skills[:2]) if core_skills else "ranking and retrieval"
    
    fit = "High" if conf >= 80 else "Moderate"
    
    summary = f"{role} with strong {skill_str} experience. {fit} confidence fit for the role."
    
    # Ensure under 25 words
    words = summary.split()
    if len(words) > 25:
        summary = " ".join(words[:25]) + "..."
        
    return summary

def explain_rejection(features):
    reasons = []
    
    tier = features.get('tier', 1)
    if tier < 3:
        reasons.append("Missing search, retrieval, or NLP experience.")
        
    if features.get('notice_days', 0) > 90:
        reasons.append("Long notice period exceeds requirements.")
        
    if not features.get('is_preferred_loc', True) and not features.get('willing_to_relocate', True):
        reasons.append("Location mismatch without willingness to relocate.")
        
    if features.get('recruiter_response_rate', 1.0) < 0.3:
        reasons.append("Weak behavioral engagement (low response rate).")
        
    yoe = features.get('yoe', 0)
    if yoe < 3 or yoe > 12:
        reasons.append(f"Outside of required experience bounds ({yoe:.1f} YoE).")
        
    if features.get('is_service_only', False):
        reasons.append("Experience heavily skewed towards service companies without product exposure.")
        
    if not reasons:
        reasons.append("Outranked by candidates with stronger semantic matches or behavioral signals.")
        
    return reasons
