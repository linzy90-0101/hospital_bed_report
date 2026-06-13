import requests

BASE = "http://127.0.0.1:8001"


def test_today_snapshot_pagination_and_hospital_filter():
    r = requests.get(f"{BASE}/api/v1/today/snapshot", params={"page": 1, "limit": 1})
    assert r.status_code == 200
    j = r.json()
    assert 'hospitals' in j
    assert len(j['hospitals']) <= 1
    assert 'hospitals_total' in j
    # if a hospital exists, test the hospital_id filter
    if j['hospitals']:
        hosp = j['hospitals'][0]
        hid = hosp.get('hospital_id') or hosp.get('hospital_name')
        r2 = requests.get(f"{BASE}/api/v1/today/snapshot", params={"hospital_id": hid})
        assert r2.status_code == 200
        j2 = r2.json()
        assert all((h.get('hospital_id') == hid or h.get('hospital_name') == hid) for h in j2.get('hospitals', []))


def test_mtd_summary_pagination():
    r = requests.get(f"{BASE}/api/v1/mtd/summary", params={"start_date": "2026-06-01", "end_date": "2026-06-13", "page": 1, "limit": 1})
    assert r.status_code == 200
    j = r.json()
    assert 'series' in j
    assert len(j['series']) <= 1
    assert 'series_total' in j


def test_mtd_hospital_trends_listing_and_single():
    r = requests.get(f"{BASE}/api/v1/mtd/hospital_trends", params={"page": 1, "limit": 2})
    assert r.status_code == 200
    j = r.json()
    assert ('hospitals' in j) or ('hospital_id' in j)
    # test single hospital trend by picking a hospital from today snapshot
    t = requests.get(f"{BASE}/api/v1/today/snapshot")
    assert t.status_code == 200
    tj = t.json()
    if tj.get('hospitals'):
        hid = tj['hospitals'][0].get('hospital_id') or tj['hospitals'][0].get('hospital_name')
        r2 = requests.get(f"{BASE}/api/v1/mtd/hospital_trends", params={"hospital_id": hid})
        assert r2.status_code == 200
        j2 = r2.json()
        assert 'series' in j2


def test_departments_table_and_hospital_filter():
    r = requests.get(f"{BASE}/api/v1/mtd/departments_table")
    assert r.status_code == 200
    j = r.json()
    assert 'rows' in j
    cols = j.get('columns', [])
    # pick a column hospital name if present beyond first 'department_name'
    if len(cols) > 1:
        hid = cols[1]
        r2 = requests.get(f"{BASE}/api/v1/mtd/departments_table", params={"hospital_id": hid})
        assert r2.status_code == 200
        j2 = r2.json()
        assert 'rows' in j2
