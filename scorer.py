def calculate_score(features):
    tier = features['tier']
    if tier == 0 or features['is_service_only']:
        return 0.0 # Disqualify

    # Base Score
    if tier == 5: base = 1.00
    elif tier == 4: base = 0.85
    elif tier == 3: base = 0.70
    elif tier == 2: base = 0.50
    else: base = 0.30
    
    # YOE penalty (strict JD requirement: 5-9 years)
    if features['yoe'] < 4 or features['yoe'] > 11:
        base *= 0.5
        
    # Location Multiplier
    loc_mult = 1.0
    if features['is_preferred_loc']:
        loc_mult = 1.05
    elif features['willing_to_relocate']:
        loc_mult = 1.00
    else:
        loc_mult = 0.90
        
    # Notice Period Multiplier
    notice_days = features['notice_days']
    if notice_days <= 30: notice_mult = 1.05
    elif notice_days <= 60: notice_mult = 1.00
    elif notice_days <= 90: notice_mult = 0.95
    else: notice_mult = 0.85
        
    # Behavioral Multiplier
    activity_mult = max(0.5, 1.0 - (features['days_since_active'] / 365.0))
    response_mult = features['recruiter_response_rate']
    github_mult = 1.0
    if features['github_activity'] >= 0:
        github_mult = 1.0 + (features['github_activity'] / 200.0)
        
    final_score = base * loc_mult * notice_mult * ((activity_mult + response_mult) / 2.0) * github_mult
    return min(final_score * 100, 100.0)
