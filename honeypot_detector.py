from datetime import datetime

def is_honeypot(candidate):
    # Rule 1: Expert skills with 0 duration
    expert_zero_duration = 0
    for skill in candidate.get('skills', []):
        if skill.get('proficiency') == 'expert' and skill.get('duration_months', -1) == 0:
            expert_zero_duration += 1
    if expert_zero_duration >= 3:
        return True, "Honeypot: Multiple expert skills with 0 months duration"

    # Rule 2: Temporal Job Impossibilities
    current_date = datetime(2026, 6, 15) # Competition baseline date
    for job in candidate.get('career_history', []):
        start_date_str = job.get('start_date')
        duration_months = job.get('duration_months', 0)
        if start_date_str and duration_months:
            try:
                start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
                max_possible_months = (current_date.year - start_date.year) * 12 + (current_date.month - start_date.month)
                if duration_months > max_possible_months + 1:
                    return True, f"Honeypot: Claimed {duration_months} months for a job started in {start_date_str}"
            except ValueError:
                pass
                
    return False, ""
