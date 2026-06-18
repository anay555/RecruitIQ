import csv

def export_csv(top_100, filepath):
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['candidate_id', 'rank', 'score', 'reasoning'])
        for i, cand in enumerate(top_100):
            writer.writerow([
                cand['candidate_id'],
                i + 1,
                f"{cand['score']:.4f}",
                cand['reasoning']
            ])
