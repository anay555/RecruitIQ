def generate_reasoning(features, score, is_honeypot=False, honeypot_reason=""):
    if is_honeypot:
        return honeypot_reason
    if features['tier'] == 0:
        return "Disqualified: Profile does not match required tech stack or experience criteria."
    if features['is_service_only']:
        return "Disqualified: Candidate career history entirely within service/consulting companies."
        
    reasons = []
    reasons.append(f"Ranked as Tier {features['tier']} match.")
    reasons.append(f"Has {features['yoe']} years of experience.")
    
    if features['notice_days'] <= 30:
        reasons.append(f"Optimal notice period ({features['notice_days']} days).")
    elif features['notice_days'] > 60:
        reasons.append(f"Extended notice period ({features['notice_days']} days).")
        
    if features['is_preferred_loc']:
        reasons.append("Located in preferred region.")
    elif features['willing_to_relocate']:
        reasons.append("Willing to relocate to preferred region.")
        
    if features['github_activity'] > 40:
        reasons.append("Strong GitHub activity.")
        
    return " ".join(reasons)
