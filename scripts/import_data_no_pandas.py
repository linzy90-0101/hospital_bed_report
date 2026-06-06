"""
Import Excel without pandas using openpyxl; write beds and occupancy_events into sqlite demo DB.
Usage: python scripts/import_data_no_pandas.py <excel-path> [<db-path>]
"""
import sys
import os
import sqlite3
from openpyxl import load_workbook
from datetime import datetime


def to_str(dt):
    if dt is None:
        return ''
    if isinstance(dt, datetime):
        return dt.strftime('%Y-%m-%d %H:%M:%S')
    return str(dt)


def import_from_excel(path, db_path=None):
    if db_path is None:
        db_path = os.path.abspath(os.path.join('backend','data','demo.db'))
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    wb = load_workbook(filename=path, read_only=True)
    ws = wb.active
    rows = ws.iter_rows(values_only=True)
    header = next(rows)
    headers = [str(h).strip() if h is not None else '' for h in header]
    # mapping similar to pandas-based script
    def map_col(name):
        lc = name.lower()
        if '科室' in name or 'department' in lc:
            return 'department'
        if '总病床' in name or 'total_beds' in lc:
            return 'total_beds'
        if '占用' in name or 'occupied' in lc:
            return 'occupied_beds'
        if '空闲' in name or 'free' in lc:
            return 'free_beds'
        if '病人' in name or 'patient' in lc:
            return 'patient_type'
        if '入院' in name or 'admit' in lc:
            return 'admit_time'
        if '预计' in name or 'discharge' in lc:
            return 'projected_discharge_time'
        if '楼层' in name or 'floor' in lc:
            return 'floor'
        if '房间' in name or 'room' in lc:
            return 'room'
        if '床位' in name or 'bed' in lc:
            return 'bed_no'
        if '医院' in name or 'hospital' in lc:
            return 'hospital'
        return name
    col_map = {i: map_col(h) for i,h in enumerate(headers)}

    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS beds (bed_id TEXT PRIMARY KEY, hospital TEXT, department TEXT, floor TEXT, room TEXT, bed_no TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS occupancy_events (id INTEGER PRIMARY KEY AUTOINCREMENT, bed_id TEXT, patient_type TEXT, admit_time TEXT, projected_discharge_time TEXT, status TEXT)''')
    conn.commit()

    for r_idx, row in enumerate(rows, start=2):
        rec = {}
        for i, val in enumerate(row):
            key = col_map.get(i)
            if not key:
                continue
            rec[key] = val
        # normalize
        hospital = rec.get('hospital','') or ''
        department = rec.get('department','') or ''
        floor = rec.get('floor','') or ''
        room = rec.get('room','') or ''
        bed_no = rec.get('bed_no','') or ''
        bed_id = '|'.join([str(hospital), str(floor), str(room), str(bed_no)])
        # parse times
        admit = rec.get('admit_time')
        proj = rec.get('projected_discharge_time')
        try:
            if isinstance(admit, datetime):
                admit_s = admit.strftime('%Y-%m-%d %H:%M:%S')
            else:
                admit_s = str(admit) if admit is not None else ''
        except Exception:
            admit_s = ''
        try:
            if isinstance(proj, datetime):
                proj_s = proj.strftime('%Y-%m-%d %H:%M:%S')
            else:
                proj_s = str(proj) if proj is not None else ''
        except Exception:
            proj_s = ''
        patient_type = rec.get('patient_type','') or ''
        occupied = rec.get('occupied_beds')
        status = 'occupied' if occupied and float(occupied) > 0 else 'free'
        # upsert bed
        c.execute('REPLACE INTO beds (bed_id,hospital,department,floor,room,bed_no) VALUES (?,?,?,?,?,?)', (bed_id,hospital,department,floor,room,bed_no))
        # insert occupancy event
        c.execute('INSERT INTO occupancy_events (bed_id,patient_type,admit_time,projected_discharge_time,status) VALUES (?,?,?,?,?)', (bed_id, patient_type, admit_s, proj_s, status))
    conn.commit()
    conn.close()
    print('Import completed')

if __name__ == '__main__':
    excel = sys.argv[1] if len(sys.argv)>1 else None
    db = sys.argv[2] if len(sys.argv)>2 else None
    if not excel:
        print('Usage: import_data_no_pandas.py <excel-path> [db-path]')
    else:
        import_from_excel(excel, db)
