import sqlite3
import pandas as pd
import os
from datetime import timezone


def aggregate(db_path=None, out_json=None):
    if db_path is None:
        db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data', 'demo.db'))
    conn = sqlite3.connect(db_path)
    # Read occupancy events and beds
    try:
        df_occ = pd.read_sql_query('SELECT * FROM occupancy_events', conn)
    except Exception:
        df_occ = pd.DataFrame()
    try:
        df_beds = pd.read_sql_query('SELECT * FROM beds', conn)
    except Exception:
        df_beds = pd.DataFrame()

    if not df_occ.empty:
        # parse admit_time as datetime (best-effort)
        df_occ['admit_time'] = pd.to_datetime(df_occ['admit_time'], errors='coerce')
        df_occ['timestamp_hour'] = df_occ['admit_time'].dt.floor('H')
        df_occ['timestamp_day'] = df_occ['admit_time'].dt.floor('D')
        group_keys = ['hospital','department']

        # hourly
        hourly = df_occ.groupby(group_keys + ['timestamp_hour']).agg(
            total_beds=pd.NamedAgg(column='bed_id', aggfunc=lambda s: s.nunique()),
            occupied_beds=pd.NamedAgg(column='status', aggfunc=lambda s: (s == 'occupied').sum())
        ).reset_index()
        hourly['free_beds'] = hourly['total_beds'] - hourly['occupied_beds']
        hourly['occupancy_rate'] = hourly['occupied_beds'] / hourly['total_beds'].replace({0:1})
        # write to DB
        hourly.rename(columns={'timestamp_hour':'timestamp'}, inplace=True)
        hourly.to_sql('metrics_hourly', conn, if_exists='replace', index=False)

        # daily
        daily = df_occ.groupby(group_keys + ['timestamp_day']).agg(
            total_beds=pd.NamedAgg(column='bed_id', aggfunc=lambda s: s.nunique()),
            occupied_beds=pd.NamedAgg(column='status', aggfunc=lambda s: (s == 'occupied').sum())
        ).reset_index()
        daily['free_beds'] = daily['total_beds'] - daily['occupied_beds']
        daily['occupancy_rate'] = daily['occupied_beds'] / daily['total_beds'].replace({0:1})
        daily.rename(columns={'timestamp_day':'timestamp'}, inplace=True)
        daily.to_sql('metrics_daily', conn, if_exists='replace', index=False)

    # export JSON package if requested
    package = {}
    if not df_beds.empty:
        package['beds'] = df_beds.to_dict(orient='records')
    if not df_occ.empty:
        # include latest daily metrics sample
        try:
            metrics = pd.read_sql_query('SELECT * FROM metrics_daily ORDER BY timestamp DESC LIMIT 500', conn)
            package['metrics_daily_sample'] = metrics.to_dict(orient='records')
        except Exception:
            package['metrics_daily_sample'] = []

    if out_json:
        import json
        os.makedirs(os.path.dirname(out_json), exist_ok=True)
        with open(out_json, 'w', encoding='utf-8') as f:
            json.dump(package, f, ensure_ascii=False, indent=2, default=str)
        print(f'Wrote demo package to {out_json}')

    conn.close()
    return package


if __name__ == '__main__':
    import sys
    db = sys.argv[1] if len(sys.argv) > 1 else None
    out = sys.argv[2] if len(sys.argv) > 2 else None
    aggregate(db, out)
