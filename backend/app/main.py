from fastapi import FastAPI, UploadFile, File, HTTPException, Query, Header
from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, JSONResponse
import sqlite3
import os
import io
import csv
import logging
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

# Allow frontend dev server to access mock API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# configure logging
logging.basicConfig(level=logging.INFO, format='[%(asctime)s] %(levelname)s %(name)s: %(message)s')
logger = logging.getLogger('hbr-mock')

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


@app.on_event('startup')
def _startup():
    logger.info('Hospital Bed Report mock service starting')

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


# --- Mock API endpoints (read demo JSON files) ---
DEMO_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'demo'))


def _read_demo_json(name: str):
    path = os.path.join(DEMO_DIR, name)
    if not os.path.exists(path):
        return None
    with open(path, 'r', encoding='utf-8') as f:
        import json
        return json.load(f)


@app.get('/api/v1/lookup/hierarchy')
def lookup_hierarchy():
    path = os.path.join(DEMO_DIR, 'openspec_master_data.json')
    # fallback to master_data_dictionary if present in openspec
    alt = os.path.join(os.path.dirname(__file__), '..', '..', 'openspec', 'changes', 'hospital-bed-report', 'master_data_dictionary.json')
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            import json
            return json.load(f)
    if os.path.exists(alt):
        with open(alt, 'r', encoding='utf-8') as f:
            import json
            return json.load(f)
    # best-effort: build from demo data_package
    pkg = _read_demo_json('data_package.json')
    if not pkg:
        return JSONResponse({'error':'no master data found'}, status_code=404)
    # derive simple hierarchy from beds
    beds = pkg.get('beds', [])
    regions = {'hk': {'region_id':'hk','region_name':'香港','subregions':[]}}
    # map hospitals to subregions by name heuristics: 港岛/九龙/新界
    hospitals = {}
    for b in beds:
        hosp = b.get('hospital') or 'unknown'
        if hosp not in hospitals:
            # assign subregion by matching keywords
            if '港' in hosp or '港岛' in hosp:
                sub = 'sr_gangdao'
            elif '九' in hosp or '九龙' in hosp:
                sub = 'sr_jiulong'
            else:
                sub = 'sr_xinjie'
            hospitals[hosp] = {'hospital_id': f"hosp_{len(hospitals)+1}", 'hospital_name': hosp, 'subregion_id': sub}
    # assemble
    subregion_map = {}
    for hosp_name, info in hospitals.items():
        subid = info['subregion_id']
        if subid not in subregion_map:
            name = '新界' if subid=='sr_xinjie' else ('港岛' if subid=='sr_gangdao' else '九龙')
            subregion_map[subid] = {'subregion_id': subid, 'subregion_name': name, 'hospitals': []}
        subregion_map[subid]['hospitals'].append({'hospital_id': info['hospital_id'], 'hospital_name': info['hospital_name']})
    regions['hk']['subregions'] = list(subregion_map.values())
    return {'data': [regions['hk']]}


@app.get('/api/v1/today/snapshot')
def api_today_snapshot(timestamp: str = None, region_id: str = None, hospital_id: str = None, department_id: str = None, page: int = 1, limit: int = 100):
    data = _read_demo_json('today.json')
    if not data:
        return JSONResponse({'error': 'today mock not found'}, status_code=404)
    # validate timestamp if provided
    if timestamp:
        try:
            # accept ISO-8601
            _ = datetime.fromisoformat(timestamp)
        except Exception:
            return JSONResponse({'error': 'invalid timestamp format, expected ISO-8601'}, status_code=400)

    # basic filtering by hospital_name/hospital_id
    hospitals = data.get('hospitals', [])
    # region filtering: prefer authoritative mapping from openspec master data
    if region_id:
        alt_path = os.path.join(os.path.dirname(__file__), '..', '..', 'openspec', 'changes', 'hospital-bed-report', 'master_data_dictionary.json')
        mapped = None
        if os.path.exists(alt_path):
            try:
                import json
                with open(alt_path, 'r', encoding='utf-8') as f:
                    md = json.load(f)
                allowed = set()
                # match region_id to either region or subregion ids
                for reg in md.get('regions', []):
                    if reg.get('region_id') == region_id:
                        for sub in reg.get('subregions', []):
                            for hosp in sub.get('hospitals', []):
                                allowed.add(hosp.get('hospital_name'))
                    for sub in reg.get('subregions', []):
                        if sub.get('subregion_id') == region_id:
                            for hosp in sub.get('hospitals', []):
                                allowed.add(hosp.get('hospital_name'))
                if allowed:
                    hospitals = [h for h in hospitals if h.get('hospital_name') in allowed or h.get('hospital_id') in allowed]
                    mapped = True
            except Exception:
                mapped = None
        if not mapped:
            # fallback heuristics using hospital_name
            def hosp_in_region(h, region):
                name = h.get('hospital_name', '')
                if region == 'hk':
                    return True
                if region in ('sr_gangdao', '港岛'):
                    return '港' in name or '岛' in name
                if region in ('sr_jiulong', '九龙'):
                    return '九' in name or '九龙' in name
                if region in ('sr_xinjie', '新界'):
                    return '新界' in name
                return False
            hospitals = [h for h in hospitals if hosp_in_region(h, region_id)]

    if hospital_id:
        hospitals = [h for h in hospitals if h.get('hospital_id') == hospital_id or h.get('hospital_name') == hospital_id]

    # filter departments_cross_table if department_id/name provided
    dxt = data.get('departments_cross_table')
    if department_id and dxt:
        rows = [r for r in dxt.get('rows', []) if r.get('department_name') == department_id or r.get('department_id') == department_id]
        dxt = {**dxt, 'rows': rows}

    # apply pagination to hospitals
    total_hosp = len(hospitals)
    start = max((page - 1) * limit, 0)
    end = start + limit
    hospitals_page = hospitals[start:end]

    resp = {
        'timestamp': data.get('timestamp'),
        'summary': data.get('summary'),
        'hospitals': hospitals_page,
        'hospitals_total': total_hosp,
        'page': page,
        'limit': limit,
        'departments_cross_table': dxt
    }
    return resp


@app.get('/api/v1/mtd/summary')
def api_mtd_summary(start_date: str = None, end_date: str = None, region_id: str = None, hospital_id: str = None, department_id: str = None, page: int = 1, limit: int = 100):
    # start_date and end_date are required per API contract
    if not start_date or not end_date:
        return JSONResponse({'error': 'start_date and end_date are required (YYYY-MM-DD)'}, status_code=400)
    # validate date format
    try:
        sd = datetime.fromisoformat(start_date)
        ed = datetime.fromisoformat(end_date)
    except Exception:
        return JSONResponse({'error': 'invalid date format, expected YYYY-MM-DD'}, status_code=400)
    data = _read_demo_json('mtd_summary.json')
    if not data:
        return JSONResponse({'error': 'mtd mock not found'}, status_code=404)
    # For demo, series is a list of daily points; apply pagination & optional filtering
    series = list(data.get('series', []))
    # if hospital_id requested, delegate to hospital_trends
    if hospital_id:
        return api_mtd_hospital_trends(start_date=start_date, end_date=end_date, hospital_id=hospital_id, page=page, limit=limit)

    total = len(series)
    s = max((page - 1) * limit, 0)
    e = s + limit
    out = {
        'start_date': start_date,
        'end_date': end_date,
        'unit': data.get('unit', 'daily_snapshot_20pm'),
        'series': series[s:e],
        'series_total': total,
        'by_region': data.get('by_region', []),
        'subregion_series': data.get('subregion_series', []),
        'hospital_series': data.get('hospital_series', []),
        'page': page,
        'limit': limit
    }
    return out


@app.get('/api/v1/mtd/hospital_trends')
def api_mtd_hospital_trends(start_date: str = None, end_date: str = None, hospital_id: str = None, page: int = 1, limit: int = 50):
    # for demo, return mtd_summary but include hospital grouping if possible
    pkg = _read_demo_json('data_package.json')
    if not pkg:
        return JSONResponse({'error':'demo package not found'}, status_code=404)
    mtd = _read_demo_json('mtd_summary.json') or {}
    # validate dates if provided
    if start_date and end_date:
        try:
            _ = datetime.fromisoformat(start_date)
            _ = datetime.fromisoformat(end_date)
        except Exception:
            return JSONResponse({'error': 'invalid date format, expected YYYY-MM-DD'}, status_code=400)

    # build hospital-level series: for demo, reuse mtd.series per hospital
    today = _read_demo_json('today.json') or {}
    hospitals = today.get('hospitals', [])
    hospital_series_list = []
    for h in hospitals:
        hs = {
            'hospital_id': h.get('hospital_id'),
            'hospital_name': h.get('hospital_name'),
            'series': mtd.get('series', [])
        }
        hospital_series_list.append(hs)

    # filter by hospital_id if provided
    if hospital_id:
        matches = [hs for hs in hospital_series_list if hs.get('hospital_id') == hospital_id or hs.get('hospital_name') == hospital_id]
        if not matches:
            return JSONResponse({'error':'hospital not found in demo'}, status_code=404)
        return matches[0]

    total_h = len(hospital_series_list)
    s = max((page - 1) * limit, 0)
    e = s + limit
    return {'hospitals': hospital_series_list[s:e], 'hospitals_total': total_h, 'page': page, 'limit': limit}


@app.get('/api/v1/mtd/departments_table')
def api_mtd_departments_table(start_date: str = None, end_date: str = None, region_id: str = None, hospital_id: str = None):
    data = _read_demo_json('departments_table.json')
    if not data:
        return JSONResponse({'error':'departments table mock not found'}, status_code=404)
    # if hospital_id provided, reduce columns to that hospital only
    if hospital_id:
        cols = data.get('columns', [])
        if hospital_id not in cols:
            return JSONResponse({'error': 'hospital not found in departments table'}, status_code=404)
        # build new rows with only that hospital values
        new_rows = []
        for r in data.get('rows', []):
            new_rows.append({'department_name': r.get('department_name'), 'values': {hospital_id: r.get('values', {}).get(hospital_id, 0)}})
        return {'columns': ['department_name', hospital_id], 'rows': new_rows}
    return data

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.exception('Unhandled exception processing request %s %s', request.method, request.url)
    return JSONResponse({'error': 'internal_server_error', 'detail': str(exc)}, status_code=500)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.warning('Validation error for request %s %s: %s', request.method, request.url, exc)
    return JSONResponse({'error': 'validation_error', 'detail': exc.errors()}, status_code=400)
    return data

