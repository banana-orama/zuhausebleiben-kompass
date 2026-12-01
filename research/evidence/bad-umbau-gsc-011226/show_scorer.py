#!/usr/bin/env python3
"""Show scorer details for the after-measurement."""
import json

raw = open('research/evidence/bad-umbau-gsc-011226/scorer_local_after.json').read()
raw = raw[raw.index('{'):]
d = json.loads(raw)
print('grades:', d['grade_distribution'])
print('optimal length blocks:', d['optimal_length_passages'])
print('top blocks:')
for b in d['top_5_citable'][:5]:
    print(f"  {b['total_score']:5.1f} | {str(b.get('heading',''))[:70]} | {b['word_count']}w")
print('bottom blocks:')
for b in d['bottom_5_citable'][:3]:
    print(f"  {b['total_score']:5.1f} | {str(b.get('heading',''))[:70]} | {b['word_count']}w")
