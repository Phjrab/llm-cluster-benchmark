"""Verify this published evidence snapshot; no network, runtime or Worker calls."""
import collections
import csv
import hashlib
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
read = lambda name: json.loads((ROOT / name).read_text())
manifest = read('MANIFEST.json')
expected = {r['path']: r for r in manifest['files']}
actual = {str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file()
          and p.name != 'MANIFEST.json' and '__pycache__' not in p.parts}
assert actual == set(expected), 'PUBLIC_FILE_LIST_CHANGED'
for name, entry in expected.items():
    path = ROOT / name
    assert path.stat().st_size == entry['size_bytes'], name
    assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256'], name
    if path.suffix == '.png':
        continue
    text = path.read_text()
    for pattern in [r'/Users/[^\s]+', r'/home/[^\s]+',
                    r'\b(?:192[.]168[.]\d+[.]\d+|10[.]\d+[.]\d+[.]\d+)\b',
                    r'github_pat_[A-Za-z0-9_]+', r'gh[pousr]_[A-Za-z0-9]{20,}',
                    r'(?i)Bearer\s+[A-Za-z0-9._-]{8,}', r'BEGIN [A-Z ]*PRIVATE KEY']:
        # Patterns are stored only in this verifier, not treated as evidence.
        if name != 'verify.py':
            assert not re.search(pattern, text), ('PRIVATE_DATA', name)
    if path.suffix == '.json':
        forbidden = {'prompt', 'response', 'password', 'ssh_password', 'authorization',
                     'dashboard_token', 'argv', 'environment', 'result_dir', 'artifact_directory'}
        def check(value):
            if isinstance(value, dict):
                assert not (forbidden & set(value)), ('PRIVATE_FIELD', name)
                for v in value.values(): check(v)
            elif isinstance(value, list):
                for v in value: check(v)
        check(json.loads(text))
    if path.suffix == '.md':
        for link in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', text):
            if '://' in link or link.startswith('#'): continue
            assert (path.parent / link.split('#')[0]).is_file(), ('BROKEN_LINK', name, link)

csv_rows = lambda name: list(csv.DictReader((ROOT / name).open()))
pi = csv_rows('pi4/run_metrics.csv')
main = [r for r in pi if r['stage'] == 'main']
assert len(main) == 80 and all(r['job_status'] == 'completed' for r in main)
assert len(pi) == 110 and len(csv_rows('pi4/failures.csv')) == 4
assert sum(int(r['requests_recorded']) for r in main) == 640
jet = [r for r in csv_rows('jetson2/run_metrics.csv') if r['stage'] == 'test']
assert len(jet) == 30
assert collections.Counter(r['job_status'] for r in jet) == {'completed': 29, 'failed': 1}
assert [sum(int(r[k]) for r in jet) for k in
        ['requests_planned', 'requests_recorded', 'successful', 'failed']] == [240, 237, 236, 1]
assert len(csv_rows('jetson2/failures.csv')) == 1
assert len(csv_rows('jetson2-v1-safety-stop/failures.csv')) == 1
jobs = read('medical/jobs.json')['jobs']
assert len(jobs) == len({j['job_id'] for j in jobs}) == 249
assert collections.Counter(j['status'] for j in jobs) == {'completed': 247, 'failed': 2}
new = [j for j in jobs if j['publication_phase'] == 'ko40']
assert len(new) == 192 and all(j['status'] == 'completed' for j in new)
assert collections.Counter(j['purpose'] for j in new) == {
    'native_input_validation_only': 96, 'main_measurement': 96}
runs, requests = read('medical/run_metrics.json'), read('medical/request_metrics.json')
assert len(runs) == len({r['run_id'] for r in runs}) == len(requests) == 120
assert set(r['run_id'] for r in runs) == {q['run_id'] for q in requests}
assert len({q['prompt_id'] for q in requests}) == 40
assert set(collections.Counter(q['model_id'] for q in requests).values()) == {40}
assert all(q['ok'] and q['input_tokens_exact'] and not q['condition_mismatch'] for q in requests)
assert sum(j['in_quality_cohort'] for j in new) == 96
assert all(m['match'] for m in read('medical/FINAL_MODEL_CHECKSUMS.json')['models'])
print(json.dumps({'status': 'PASS', 'public_files': len(expected), 'pi_main_runs': 80,
                  'jetson_test_trials': 30, 'jetson_failed': 1,
                  'medical_main_runs': 120, 'medical_unique_jobs': 249}))
