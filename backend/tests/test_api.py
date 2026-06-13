import requests

BASE = 'http://127.0.0.1:8001'


def test_today_snapshot():
    r = requests.get(f'{BASE}/api/v1/today/snapshot')
    assert r.status_code == 200
    j = r.json()
    assert 'timestamp' in j
    assert 'summary' in j
    assert 'hospitals' in j


def test_today_invalid_timestamp():
    r = requests.get(f'{BASE}/api/v1/today/snapshot?timestamp=not-a-timestamp')
    assert r.status_code == 400


def test_mtd_summary_requires_dates():
    r = requests.get(f'{BASE}/api/v1/mtd/summary')
    assert r.status_code == 400


def test_mtd_summary_with_dates():
    r = requests.get(f'{BASE}/api/v1/mtd/summary?start_date=2026-06-01&end_date=2026-06-13')
    assert r.status_code == 200
    j = r.json()
    assert 'series' in j


def test_lookup_hierarchy():
    r = requests.get(f'{BASE}/api/v1/lookup/hierarchy')
    assert r.status_code == 200
    j = r.json()
    assert isinstance(j, dict)

