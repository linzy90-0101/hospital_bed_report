from fastapi import FastAPI, UploadFile, File, HTTPException, Query, Header
from fastapi.responses import StreamingResponse, JSONResponse
import sqlite3
import os
import io
import csv
from typing import Optional
from datetime import datetime
import hmac
import hashlib
import base64

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'demo.db')
DB_PATH = os.path.abspath(DB_PATH)
DATA_DIR = os.path.dirname(DB_PATH)
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR, exist_ok=True)

app = FastAPI(title='Hospital Bed Report Demo')

# Simple JWT-like helpers using HMAC-SHA256 (no external deps) for demo purposes
SECRET = os.environ.get('HBR_SECRET', 'dev-secret')


def _b64u(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('ascii')


def _sign(payload_b64: str) -> str:
    return _b64u(hmac.new(SECRET.encode('utf-8'), payload_b64.encode('ascii'), hashlib.sha256).digest())


def create_token(payload: dict) -> str:
    header = _b64u(b'{"alg":"HS256","typ":"JWT"}')
    import json
    payload_bytes = json.dumps(payload, separators=(',', ':')).encode('utf-8')
    payload_b64 = _b64u(payload_bytes)
    sig = _sign(header + '.' + payload_b64)
    return header + '.' + payload_b64 + '.' + sig


def verify_token(token: str) -> Optional[dict]:
    try:
        parts = token.split('.')
        if len(parts) != 3:
            return None
        header, payload_b64, sig = parts
        expected = _sign(header + '.' + payload_b64)
        if not hmac.compare_digest(expected, sig):
            return None
        payload_json = base64.urlsafe_b64decode(payload_b64 + '==')
        import json
        return json.loads(payload_json)
    except Exception:
        return None


def ensure_tables():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS beds (
        bed_id TEXT PRIMARY KEY,
        hospital TEXT,
        department TEXT,
        floor TEXT,
        room TEXT,
        bed_no TEXT
    )
    ''')
    c.execute('''
    CREATE TABLE IF NOT EXISTS occupancy_events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        bed_id TEXT,
        patient_type TEXT,
        admit_time TEXT,
        projected_discharge_time TEXT,
        status TEXT
    )
    ''')
    conn.commit()
    conn.close()

ensure_tables()


@app.post('/auth/token')
async def get_token(creds: dict):
    # Demo: accept username/password in JSON and return token
    username = creds.get('username')
    password = creds.get('password')
    # simple hardcoded demo user
    if username == 'admin' and password == 'password':
        payload = {'sub': username, 'role': 'admin', 'iat': int(datetime.utcnow().timestamp())}
        token = create_token(payload)
        return {'access_token': token, 'token_type': 'bearer'}
    raise HTTPException(status_code=401, detail='invalid credentials')


@app.post('/api/import')
async def import_excel(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        tmp = os.path.join(DATA_DIR, 'upload.xlsx')
        with open(tmp, 'wb') as f:
            f.write(contents)
        # call ETL: prefer pandas-based if available, else fallback to openpyxl script
        try:
            from ..etl import import_data as import_data_pandas
            import_data_pandas.import_from_excel(tmp, DB_PATH)
        except Exception:
            try:
                from ..scripts import import_data_no_pandas as import_data_no_pandas
                import_data_no_pandas.import_from_excel(tmp, DB_PATH)
            except Exception as e:
                # try top-level etl script
                from ..etl import import_data_no_pandas as import_data_no_pandas2
                import_data_no_pandas2.import_from_excel(tmp, DB_PATH)
        return {'status': 'ok'}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get('/api/beds')
def get_beds(hospital: Optional[str] = None, department: Optional[str] = None, floor: Optional[str] = None, status: Optional[str] = None, page: int = 1, limit: int = 50):
    offset = max(page - 1, 0) * limit
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    query = 'SELECT bed_id, hospital, department, floor, room, bed_no FROM beds'
    clauses = []
    params = []
    if hospital:
        clauses.append('hospital = ?')
        params.append(hospital)
    if department:
        clauses.append('department = ?')
        params.append(department)
    if floor:
        clauses.append('floor = ?')
        params.append(floor)
    if clauses:
        query += ' WHERE ' + ' AND '.join(clauses)
    query += ' LIMIT ? OFFSET ?'
    params.extend([limit, offset])
    c.execute(query, params)
    rows = c.fetchall()
    # if status filter requested, join with latest occupancy_events per bed
    results = []
    for r in rows:
        bed = {'bed_id': r[0], 'hospital': r[1], 'department': r[2], 'floor': r[3], 'room': r[4], 'bed_no': r[5]}
        if status:
            c2 = conn.cursor()
            c2.execute('SELECT status FROM occupancy_events WHERE bed_id=? ORDER BY id DESC LIMIT 1', (bed['bed_id'],))
            sr = c2.fetchone()
            cur_status = sr[0] if sr else 'free'
            if cur_status != status:
                continue
            bed['status'] = cur_status
        else:
            c2 = conn.cursor()
            c2.execute('SELECT status FROM occupancy_events WHERE bed_id=? ORDER BY id DESC LIMIT 1', (bed['bed_id'],))
            sr = c2.fetchone()
            bed['status'] = sr[0] if sr else 'free'
        results.append(bed)
    conn.close()
    return {'beds': results, 'page': page, 'limit': limit}


@app.get('/api/metrics')
def get_metrics(group_by: str = Query('department', regex='^(department|hospital)$'), start: Optional[str] = None, end: Optional[str] = None, page: int = 1, limit: int = 500):
    # use precomputed metrics_daily if exists
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    params = []
    where = []
    if start:
        where.append("timestamp >= ?")
        params.append(start)
    if end:
        where.append("timestamp <= ?")
        params.append(end)
    where_clause = (' WHERE ' + ' AND '.join(where)) if where else ''
    # group_by is either department or hospital
    try:
        query = f"SELECT {group_by} as group_key, timestamp, total_beds, occupied_beds, free_beds, occupancy_rate FROM metrics_daily {where_clause} ORDER BY timestamp DESC LIMIT ? OFFSET ?"
        offset = max(page - 1, 0) * limit
        params_ext = params + [limit, offset]
        c.execute(query, params_ext)
        rows = c.fetchall()
        data = []
        for r in rows:
            data.append({'group_key': r[0], 'timestamp': r[1], 'total_beds': r[2], 'occupied_beds': r[3], 'free_beds': r[4], 'occupancy_rate': r[5]})
        conn.close()
        return {'time_series': data, 'page': page, 'limit': limit}
    except Exception:
        # fallback: aggregate on the fly
        query = f"SELECT b.{group_by} as group_key, substr(oe.admit_time,1,10) || ' 00:00:00' as timestamp, COUNT(DISTINCT oe.bed_id) as total_beds, SUM(CASE WHEN oe.status='occupied' THEN 1 ELSE 0 END) as occupied_beds FROM occupancy_events oe JOIN beds b ON oe.bed_id=b.bed_id GROUP BY group_key, timestamp ORDER BY timestamp DESC LIMIT ? OFFSET ?"
        offset = max(page - 1, 0) * limit
        c.execute(query, (limit, offset))
        rows = c.fetchall()
        data = []
        for r in rows:
            total = r[2] or 0
            occ = r[3] or 0
            data.append({'group_key': r[0], 'timestamp': r[1], 'total_beds': total, 'occupied_beds': occ, 'free_beds': total-occ, 'occupancy_rate': (occ/total if total else 0)})
        conn.close()
        return {'time_series': data, 'page': page, 'limit': limit}


@app.get('/api/export')
def export_beds(hospital: Optional[str] = None, department: Optional[str] = None, floor: Optional[str] = None, authorization: Optional[str] = Header(None)):
    # require Authorization: Bearer <token>
    if not authorization or not authorization.startswith('Bearer '):
        raise HTTPException(status_code=401, detail='Missing or invalid Authorization header')
    token = authorization.split(' ',1)[1]
    payload = verify_token(token)
    if not payload or payload.get('role') != 'admin':
        raise HTTPException(status_code=403, detail='Insufficient privileges')
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    query = 'SELECT bed_id, hospital, department, floor, room, bed_no FROM beds'
    clauses = []
    params = []
    if hospital:
        clauses.append('hospital = ?')
        params.append(hospital)
    if department:
        clauses.append('department = ?')
        params.append(department)
    if floor:
        clauses.append('floor = ?')
        params.append(floor)
    if clauses:
        query += ' WHERE ' + ' AND '.join(clauses)

    def iter_csv():
        out = io.StringIO()
        writer = csv.writer(out)
        header = ['bed_id','hospital','department','floor','room','bed_no','status','admit_time','projected_discharge_time']
        writer.writerow(header)
        yield out.getvalue().encode('utf-8')
        out.seek(0); out.truncate(0)
        for row in c.execute(query, params):
            bed_id = row[0]
            c2 = conn.cursor()
            c2.execute('SELECT patient_type, admit_time, projected_discharge_time, status FROM occupancy_events WHERE bed_id=? ORDER BY id DESC LIMIT 1', (bed_id,))
            r2 = c2.fetchone()
            patient_type = r2[0] if r2 else ''
            admit = r2[1] if r2 else ''
            proj = r2[2] if r2 else ''
            status = r2[3] if r2 else 'free'
            writer.writerow([row[0],row[1],row[2],row[3],row[4],row[5],status,admit,proj])
            yield out.getvalue().encode('utf-8')
            out.seek(0); out.truncate(0)
        conn.close()

    return StreamingResponse(iter_csv(), media_type='text/csv', headers={'Content-Disposition':'attachment; filename="beds_export.csv"'})


@app.get('/api/package')
def get_package():
    # return the demo package JSON
    pkg_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'demo', 'data_package.json'))
    if not os.path.exists(pkg_path):
        return JSONResponse({'error':'demo package not found'}, status_code=404)
    with open(pkg_path, 'r', encoding='utf-8') as f:
        import json
        return json.load(f)

