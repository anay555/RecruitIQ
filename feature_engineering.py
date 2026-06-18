from schema import SERVICE_COMPANIES, PREFERRED_LOCATIONS

def get_tier(candidate):
    summary = candidate.get('profile', {}).get('summary', '').lower()
    title = candidate.get('profile', {}).get('current_title', '').lower()
    
    # Must be tech
    if not any(t in title for t in ['engineer', 'developer', 'scientist', 'ml', 'ai', 'data']):
        return 0
        
    if "connect users with relevant information at scale" in summary:
        return 5
    elif "focus on search, retrieval, and ranking" in summary:
        return 4
    elif "recommendation systems" in summary and "nlp" in summary:
        return 3
    elif "machine learning" in summary or "ai" in summary:
        return 2
    elif "backend" in summary or "data" in summary:
        return 1
    return 0

def check_service_only(candidate):
    jobs = candidate.get('career_history', [])
    if not jobs: return False
    for job in jobs:
        company = job.get('company', '').lower()
        is_service = False
        for sc in SERVICE_COMPANIES:
            if sc in company:
                is_service = True
                break
        if not is_service:
            return False
    return True

def extract_features(candidate):
    profile = candidate.get('profile', {})
    signals = candidate.get('redrob_signals', {})
    
    tier = get_tier(candidate)
    is_service_only = check_service_only(candidate)
    
    yoe = profile.get('years_of_experience', 0)
    
    loc = profile.get('location', '').lower()
    is_preferred_loc = any(p in loc for p in PREFERRED_LOCATIONS)
    willing_to_relocate = signals.get('willing_to_relocate', False)
    
    notice_days = signals.get('notice_period_days', 90)
    
    
    last_active = signals.get('last_active_date')
    days_since_active = 180
    if last_active:
        from datetime import datetime
        try:
            last_date = datetime.strptime(last_active, "%Y-%m-%d")
            base_date = datetime(2026, 6, 15)
            days_since_active = (base_date - last_date).days
        except Exception:
            pass
            
    return {
        'candidate_id': candidate.get('candidate_id'),
        'tier': tier,
        'yoe': yoe,
        'is_service_only': is_service_only,
        'is_preferred_loc': is_preferred_loc,
        'willing_to_relocate': willing_to_relocate,
        'notice_days': notice_days,
        'recruiter_response_rate': signals.get('recruiter_response_rate', 0.5),
        'days_since_active': days_since_active,
        'github_activity': signals.get('github_activity_score', -1)
    }
