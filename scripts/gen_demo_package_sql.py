"""
Generate demo package JSON without pandas by querying sqlite.
Usage: python scripts/gen_demo_package_sql.py [<db-path>] [<out-json>]
"""
import sqlite3
import json
import os


def gen(db_path=None, out_json=None):
    if db_path is None:
        db_path = os.path.abspath('backend/data/demo.db')
    if out_json is None:
        out_json = os.path.abspath('demo/data_package.json')
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    package = {}
    try:
        cur.execute('SELECT bed_id,hospital,department,floor,room,bed_no FROM beds')
        rows = cur.fetchall()
        package['beds'] = [dict(bed_id=r[0], hospital=r[1], department=r[2], floor=r[3], room=r[4], bed_no=r[5]) for r in rows]
    except Exception:
        package['beds'] = []
    try:
        cur.execute('SELECT hospital,department,timestamp,total_beds,occupied_beds,free_beds,occupancy_rate FROM metrics_daily ORDER BY timestamp DESC LIMIT 1000')
        rows = cur.fetchall()
        package['metrics_daily'] = [dict(hospital=r[0], department=r[1], timestamp=r[2], total_beds=r[3], occupied_beds=r[4], free_beds=r[5], occupancy_rate=r[6]) for r in rows]
    except Exception:
        package['metrics_daily'] = []
    # attach metadata for UI and auditing
    try:
        cur.execute('SELECT COUNT(*) FROM occupancy_events')
        raw_rows = cur.fetchone()[0]
    except Exception:
        raw_rows = None
    try:
        cur.execute('SELECT COUNT(*) FROM beds')
        total_beds = cur.fetchone()[0]
    except Exception:
        total_beds = None
    try:
        cur.execute('SELECT MAX(timestamp) FROM metrics_daily')
        last_ts = cur.fetchone()[0]
    except Exception:
        last_ts = None
    package['meta'] = {
        'generated_at': __import__('datetime').datetime.utcnow().isoformat() + 'Z',
        'db_path': db_path,
        'raw_rows': raw_rows,
        'total_beds': total_beds,
        'metrics_last_timestamp': last_ts
    }
    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump(package, f, ensure_ascii=False, indent=2)
    print('Generated demo package at', out_json)
    conn.close()

if __name__ == '__main__':
    import sys
    db = sys.argv[1] if len(sys.argv)>1 else None
    out = sys.argv[2] if len(sys.argv)>2 else None
    gen(db,out)
