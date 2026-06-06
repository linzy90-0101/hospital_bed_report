"""
Aggregate metrics using SQLite only (no pandas). Creates metrics_hourly and metrics_daily tables.
Usage: python backend/etl/aggregate_sql.py [<db-path>]
"""
import sqlite3
import os
from datetime import datetime


def aggregate_sql(db_path=None):
    if db_path is None:
        db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data', 'demo.db'))
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    # ensure beds and occupancy_events exist
    c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='occupancy_events'")
    if not c.fetchone():
        print('occupancy_events table not found')
        conn.close()
        return
    # create metrics_hourly: snapshot per department using latest event per bed
    c.execute('DROP TABLE IF EXISTS metrics_hourly')
    c.execute("""
    CREATE TABLE metrics_hourly AS
    SELECT b.hospital as hospital,
           b.department as department,
           strftime('%Y-%m-%d %H:00:00', (SELECT MAX(admit_time) FROM occupancy_events)) as timestamp,
           COUNT(*) as total_beds,
           SUM(CASE WHEN le.status='occupied' THEN 1 ELSE 0 END) as occupied_beds
    FROM beds b
    LEFT JOIN (
      SELECT oe1.bed_id, oe1.status
      FROM occupancy_events oe1
      JOIN (
        SELECT bed_id, MAX(admit_time) as maxt FROM occupancy_events GROUP BY bed_id
      ) m ON oe1.bed_id = m.bed_id AND oe1.admit_time = m.maxt
    ) le ON b.bed_id = le.bed_id
    GROUP BY b.hospital, b.department
    """)
    c.execute('ALTER TABLE metrics_hourly ADD COLUMN free_beds INTEGER')
    c.execute('ALTER TABLE metrics_hourly ADD COLUMN occupancy_rate REAL')
    # compute derived columns
    c.execute('UPDATE metrics_hourly SET free_beds = total_beds - occupied_beds')
    c.execute("UPDATE metrics_hourly SET occupancy_rate = CASE WHEN total_beds=0 THEN 0 ELSE occupied_beds*1.0/total_beds END")
    # daily (snapshot per department using latest event per bed)
    c.execute('DROP TABLE IF EXISTS metrics_daily')
    c.execute("""
    CREATE TABLE metrics_daily AS
    SELECT b.hospital as hospital,
           b.department as department,
           strftime('%Y-%m-%d 00:00:00', (SELECT MAX(admit_time) FROM occupancy_events)) as timestamp,
           COUNT(*) as total_beds,
           SUM(CASE WHEN le.status='occupied' THEN 1 ELSE 0 END) as occupied_beds
    FROM beds b
    LEFT JOIN (
      SELECT oe1.bed_id, oe1.status
      FROM occupancy_events oe1
      JOIN (
        SELECT bed_id, MAX(admit_time) as maxt FROM occupancy_events GROUP BY bed_id
      ) m ON oe1.bed_id = m.bed_id AND oe1.admit_time = m.maxt
    ) le ON b.bed_id = le.bed_id
    GROUP BY b.hospital, b.department
    """)
    c.execute('ALTER TABLE metrics_daily ADD COLUMN free_beds INTEGER')
    c.execute('ALTER TABLE metrics_daily ADD COLUMN occupancy_rate REAL')
    c.execute('UPDATE metrics_daily SET free_beds = total_beds - occupied_beds')
    c.execute("UPDATE metrics_daily SET occupancy_rate = CASE WHEN total_beds=0 THEN 0 ELSE occupied_beds*1.0/total_beds END")
    conn.commit()
    print('Aggregated metrics into metrics_hourly and metrics_daily')
    conn.close()

if __name__ == '__main__':
    import sys
    db = sys.argv[1] if len(sys.argv)>1 else None
    aggregate_sql(db)
