import json
import os
import sys

sys.path.append(r"C:\Users\Lenovo\Downloads\india runs")
sys.path.append(r"C:\Users\Lenovo\Downloads\india runs\recruit_iq")

from feature_engineering import extract_features
from honeypot_detector import is_honeypot
from recruiter_trust import calculate_confidence_score

def main():
    candidates_jsonl = r"C:\Users\Lenovo\Downloads\india runs\[PUB] India_runs_data_and_ai_challenge\India_runs_data_and_ai_challenge\candidates.jsonl"
    
    scored_candidates = []
    
    print("Processing candidates...")
    with open(candidates_jsonl, 'r', encoding='utf-8') as f:
        for line in f:
            cand = json.loads(line)
            cid = cand.get('candidate_id')
            
            hp_flag, _ = is_honeypot(cand)
            if hp_flag: continue
                
            features = extract_features(cand)
            
            if features['is_service_only']: continue
            
            country = cand.get('profile', {}).get('country', '').strip().lower()
            relocate = cand.get('redrob_signals', {}).get('willing_to_relocate', False)
            if country != '' and country != 'india' and not relocate: continue
                
            if features['yoe'] < 3.0 or features['yoe'] > 12.0: continue
                
            tier = features['tier']
            if tier < 3: continue
                
            # Variant 2 Strict Tier
            loc_mult = 1.05 if features['is_preferred_loc'] else (1.00 if features['willing_to_relocate'] else 0.90)
            
            notice_days = features['notice_days']
            if notice_days <= 30: notice_mult = 1.05
            elif notice_days <= 60: notice_mult = 1.00
            elif notice_days <= 90: notice_mult = 0.95
            else: notice_mult = 0.85
            
            active = features['days_since_active']
            response = features['recruiter_response_rate']
            github = features['github_activity']
            
            activity_mult = max(0.8, 1.0 - (active / 365.0))
            response_mult = max(0.5, response)
            behav_base = (activity_mult + response_mult) / 2.0
            
            github_mult = 1.0
            if github >= 0:
                github_mult = 1.0 + (github / 400.0)
                
            behav_mult = behav_base * github_mult
            
            score_within_tier = loc_mult * notice_mult * behav_mult
            final_score = (tier * 100.0) + score_within_tier
            
            scored_candidates.append({
                'candidate_id': cid,
                'score': final_score,
                'features': features,
                'career_history': cand.get('career_history', [])
            })
            
    for c in scored_candidates:
        c['score_rounded'] = round(c['score'], 4)
        c['confidence'] = calculate_confidence_score(c['features'])
        
    scored_candidates.sort(key=lambda x: (-x['score_rounded'], x['candidate_id']))
    
    top_100 = scored_candidates[:100]
    
    # Save to JSON
    out_path = r"C:\Users\Lenovo\Downloads\india runs\recruit_iq\ui_data.json"
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(top_100, f, indent=2)
        
    print(f"Generated {out_path} with {len(top_100)} candidates.")

if __name__ == '__main__':
    main()
