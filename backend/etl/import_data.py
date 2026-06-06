import pandas as pd
import sqlite3
import os
from datetime import datetime


def import_from_excel(path, db_path=None):
    if db_path is None:
        db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data', 'demo.db'))
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    # Attempt to read with pandas
    if not os.path.exists(path):
        raise FileNotFoundError(f"Excel file not found: {path}")
    df = pd.read_excel(path)
    # Normalize column names to expected set
    df.columns = [c.strip() for c in df.columns]
    # Expected columns (best-effort mapping)
    # mapping: 科室名称 -> department, 总病床数 -> total_beds, 占用病床数 -> occupied_beds, 空闲病床数 -> free_beds, 病人类型 -> patient_type, 入院时间 -> admit_time, 预计出院时间 -> projected_discharge_time, 病区楼层 -> floor, 房间号 -> room, 床位号 -> bed_no
    col_map = {}
    for c in df.columns:
        lc = c.lower()
        if '科室' in c or 'department' in lc:
            col_map[c] = 'department'
        elif '总病床' in c or 'total_beds' in lc:
            col_map[c] = 'total_beds'
        elif '占用' in c or 'occupied' in lc:
            col_map[c] = 'occupied_beds'
        elif '空闲' in c or 'free' in lc:
            col_map[c] = 'free_beds'
        elif '病人' in c or 'patient' in lc:
            col_map[c] = 'patient_type'
        elif '入院' in c or 'admit' in lc:
            col_map[c] = 'admit_time'
        elif '预计' in c or 'discharge' in lc:
            col_map[c] = 'projected_discharge_time'
        elif '楼层' in c or 'floor' in lc:
            col_map[c] = 'floor'
        elif '房间' in c or 'room' in lc:
            col_map[c] = 'room'
        elif '床位' in c or 'bed' in lc:
            col_map[c] = 'bed_no'
        elif '医院' in c or 'hospital' in lc:
            col_map[c] = 'hospital'
    df = df.rename(columns=col_map)
    # create bed_id as hospital|room|bed_no if available
    def make_bed_id(row):
        parts = []
        for k in ['hospital','floor','room','bed_no','department']:
            parts.append(str(row.get(k,'')))
        return '|'.join(parts)
    df['bed_id'] = df.apply(make_bed_id, axis=1)

    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    # create tables
    c.execute('''CREATE TABLE IF NOT EXISTS beds (bed_id TEXT PRIMARY KEY, hospital TEXT, department TEXT, floor TEXT, room TEXT, bed_no TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS occupancy_events (id INTEGER PRIMARY KEY AUTOINCREMENT, bed_id TEXT, patient_type TEXT, admit_time TEXT, projected_discharge_time TEXT, status TEXT)''')
    conn.commit()
    # upsert beds
    beds = df[['bed_id','hospital','department','floor','room','bed_no']].drop_duplicates(subset=['bed_id']).fillna('')
    for _, row in beds.iterrows():
        c.execute('REPLACE INTO beds (bed_id,hospital,department,floor,room,bed_no) VALUES (?,?,?,?,?,?)', tuple(row.values))
    # insert occupancy events per row
    for _, row in df.iterrows():
        admit = row.get('admit_time')
        proj = row.get('projected_discharge_time')
        status = 'occupied' if row.get('occupied_beds') and row.get('occupied_beds')>0 else 'free'
        c.execute('INSERT INTO occupancy_events (bed_id,patient_type,admit_time,projected_discharge_time,status) VALUES (?,?,?,?,?)', (
            row.get('bed_id'), row.get('patient_type',''), str(admit), str(proj), status
        ))
    conn.commit()
    conn.close()


if __name__ == '__main__':
    import sys
    if len(sys.argv) < 2:
        print('Usage: import_data.py <excel-path> [db-path]')
        sys.exit(1)
    excel = sys.argv[1]
    db = sys.argv[2] if len(sys.argv) > 2 else None
    import_from_excel(excel, db)
