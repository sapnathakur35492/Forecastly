import requests
import json
import time

s = requests.Session()
r_home = s.get('http://127.0.0.1:8000/')
csrf = s.cookies.get('csrftoken', '')

print('=== Testing AI Segmentation ===')
r = s.post('http://127.0.0.1:8000/api/generate/', 
    json={'market_name': 'Electric Vehicle Battery'},
    headers={'X-CSRFToken': csrf, 'Content-Type': 'application/json'})

print('Status:', r.status_code)
d = r.json()
print('Report ID:', d.get('report_id'))
print('Market:', d.get('market_name'))
segs = d.get('segments', [])
print('Segments count:', len(segs))
for seg in segs:
    subs = seg.get('subsegments', [])
    if not subs:
        subs = seg.get('items', [])
    print(f'  {seg.get("name")}: {len(subs)} subs, last={subs[-1] if subs else "?"}')
    assert len(subs) <= 6, f'Too many subsegments: {len(subs)}'
    assert subs[-1].lower().strip() == 'others', f'Last sub not Others: {subs[-1]}'
assert len(segs) <= 4, f'Too many segments: {len(segs)}'
print('Validation PASSED!')

rid = d.get('report_id')
print('\n=== Testing Report Update ===')
r2 = s.post(f'http://127.0.0.1:8000/api/report/update/{rid}/',
    json={'countries': ['Global', 'US', 'Germany', 'China']},
    headers={'X-CSRFToken': csrf})
print('Update Status:', r2.status_code)

print('\n=== Testing Demo Excel Download ===')
dl_url = f'http://127.0.0.1:8000/api/download/{rid}/enterprise/?demo=true&base_year=2024&forecast_year=2033&metric=revenue&currency=USD&global=true'
r3 = s.get(dl_url)
print('Download Status:', r3.status_code)
print('Content-Type:', r3.headers.get('Content-Type'))
print('File size:', len(r3.content), 'bytes')

if r3.status_code == 200:
    print('ALL TESTS PASSED SUCCESSFULLY!')
else:
    print('Error downloading Excel:', r3.text)
