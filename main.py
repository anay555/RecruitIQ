import os
from data_loader import load_candidates
from honeypot_detector import is_honeypot
from feature_engineering import extract_features
from scorer import calculate_score
from reasoning import generate_reasoning
from export_submission import export_csv
from validator import validate_top_100
import time

def main():
    print("Starting RecruitIQ Pipeline...")
    start_time = time.time()
    
    filepath = os.path.join('..', '[PUB] India_runs_data_and_ai_challenge', 'India_runs_data_and_ai_challenge', 'candidates.jsonl')
    
    scored_candidates = []
    
    count = 0
    honeypot_count = 0
    
    for candidate in load_candidates(filepath):
        count += 1
        
        hp_flag, hp_reason = is_honeypot(candidate)
        if hp_flag:
            honeypot_count += 1
            # Honeypots score 0
            scored_candidates.append({
                'candidate_id': candidate.get('candidate_id'),
                'score': 0.0,
                'reasoning': hp_reason,
                'features': {}
            })
            continue
            
        features = extract_features(candidate)
        score = calculate_score(features)
        
        scored_candidates.append({
            'candidate_id': features['candidate_id'],
            'score': score,
            'features': features
        })
        
        if count % 10000 == 0:
            print(f"Processed {count} candidates...")
            
    # Tie breaking logic
    def sort_key(c):
        score = c['score']
        features = c.get('features', {})
        yoe = features.get('yoe', 0)
        notice = features.get('notice_days', 999)
        cid = c['candidate_id']
        return (-score, -yoe, notice, cid)
        
    print(f"Total processed: {count}. Detected {honeypot_count} honeypots.")
    print("Sorting candidates...")
    scored_candidates.sort(key=sort_key)
    
    # Grab Top 100
    top_100 = scored_candidates[:100]
    
    # Generate reasoning for top 100
    for cand in top_100:
        if cand['score'] > 0:
            cand['reasoning'] = generate_reasoning(cand['features'], cand['score'])
        else:
            if 'Honeypot' not in cand.get('reasoning', ''):
                cand['reasoning'] = generate_reasoning(cand.get('features', {'tier': 0}), cand['score'])
    
    if validate_top_100(top_100):
        export_csv(top_100, 'submission.csv')
        print(f"Saved submission.csv successfully in {time.time() - start_time:.2f} seconds.")
    else:
        print("Failed validation.")

if __name__ == '__main__':
    main()
