def validate_top_100(top_100):
    if len(top_100) != 100:
        print(f"Validation Error: Expected 100 candidates, got {len(top_100)}")
        return False
        
    for i in range(1, len(top_100)):
        if top_100[i]['score'] > top_100[i-1]['score']:
            print(f"Validation Error: Scores must be non-increasing. Rank {i+1} has higher score than Rank {i}.")
            return False
            
    # Check for duplicate IDs
    ids = set([c['candidate_id'] for c in top_100])
    if len(ids) != 100:
        print("Validation Error: Duplicate candidate IDs found in top 100.")
        return False
        
    print("Validation Passed: Output strictly matches constraints.")
    return True
