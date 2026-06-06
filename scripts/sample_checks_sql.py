"""
Simple SQL-based sample checks to validate aggregates.
Usage: python scripts/sample_checks_sql.py [<db-path>]
"""
import sqlite3
import os


def run_checks(db_path=None):
    if db_path is None:
        db_path = os.path.abspath('backend/data/demo.db')
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    try:
        cur.execute('SELECT COUNT(*) FROM occupancy_events')
        raw = cur.fetchone()[0]
    except Exception as e:
        print('Error reading occupancy_events:', e)
        return False
    try:
        cur.execute('SELECT SUM(occupied_beds) FROM metrics_daily')
        agg = cur.fetchone()[0]
    except Exception as e:
        print('Error reading metrics_daily:', e)
        agg = None
    print('Raw occupancy rows:', raw)
    print('Aggregated occupied_beds sum (metrics_daily):', agg)
    conn.close()
    return True

if __name__ == '__main__':
    import sys
    db = sys.argv[1] if len(sys.argv)>1 else None
    run_checks(db)
