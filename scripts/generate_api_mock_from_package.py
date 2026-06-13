import json
import os
from datetime import datetime, time, timezone, timedelta

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PACKAGE_PATH = os.path.join(ROOT, 'demo', 'data_package.json')
OUT_DIR = os.path.join(ROOT, 'demo')

def load_package(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def iso20_today():
    # today's 20:00 in Asia/Hong_Kong (UTC+8)
    now = datetime.now(timezone.utc).astimezone()
    # produce local 20:00 with offset
    today = datetime.now()
    twenty = datetime.combine(today.date(), time(20,0))
    # assume local system is correct tz; append +08:00 explicitly
    tz = timedelta(hours=8)
    tzinfo = timezone(tz)
    return twenty.replace(tzinfo=tzinfo).isoformat()


def aggregate_hospitals(metrics_daily):
    # metrics_daily: list of {hospital, department, total_beds, occupied_beds, free_beds}
    hospitals = {}
    for r in metrics_daily:
        hosp = r.get('hospital')
        if hosp not in hospitals:
            hospitals[hosp] = {'hospital_name': hosp, 'total_beds':0, 'available_beds':0, 'occupied_beds':0}
        # some fields might be named free_beds
        total = r.get('total_beds') or 0
        free = r.get('free_beds') or r.get('available_beds') or 0
        occ = r.get('occupied_beds') or (total - free if total else 0)
        hospitals[hosp]['total_beds'] += int(total)
        hospitals[hosp]['available_beds'] += int(free)
        hospitals[hosp]['occupied_beds'] += int(occ)
    # compute occupancy_rate
    out = []
    for h,v in hospitals.items():
        total = v['total_beds']
        occ = v['occupied_beds']
        rate = round((occ/total*100) if total else 0, 2)
        out.append({'hospital_id': h, 'hospital_name': v['hospital_name'], 'total_beds': total, 'available_beds': v['available_beds'], 'occupied_beds': occ, 'occupancy_rate': rate})
    return out


def aggregate_region(hospitals):
    total = sum(h['total_beds'] for h in hospitals)
    avail = sum(h['available_beds'] for h in hospitals)
    occ = sum(h['occupied_beds'] for h in hospitals)
    rate = round((occ/total*100) if total else 0, 2)
    return {'region_id':'hk','region_name':'香港','total_beds': total, 'available_beds': avail, 'occupied_beds': occ, 'occupancy_rate': rate}


def departments_cross_table(metrics_daily):
    # collect unique hospitals and departments
    hospitals = sorted({r.get('hospital') for r in metrics_daily})
    departments = sorted({r.get('department') for r in metrics_daily})
    rows = []
    for d in departments:
        values = {}
        for h in hospitals:
            # find matching metric
            val = next((r.get('free_beds') or r.get('available_beds') or 0 for r in metrics_daily if r.get('hospital')==h and r.get('department')==d), 0)
            values[h] = int(val or 0)
        rows.append({'department_name': d, 'values': values})
    return {'columns': ['department_name'] + hospitals, 'rows': rows}


def make_mtd_series(metrics_daily):
    # no time series present in demo package; make a single-day series using aggregated numbers
    today_str = datetime.now().date().isoformat()
    total = sum(r.get('total_beds') or 0 for r in metrics_daily)
    avail = sum(r.get('free_beds') or r.get('available_beds') or 0 for r in metrics_daily)
    occ = sum(r.get('occupied_beds') or 0 for r in metrics_daily)
    rate = round((occ/total*100) if total else 0, 2)
    return {'start_date': today_str, 'end_date': today_str, 'unit':'daily_snapshot_20pm', 'series': [{'date': today_str, 'total_beds': total, 'available_beds': avail, 'occupied_beds': occ, 'occupancy_rate': rate}]}


def write_json(path, obj):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)


def main():
    pkg = load_package(PACKAGE_PATH)
    metrics = pkg.get('metrics_daily', [])
    if not metrics:
        print('No metrics_daily found in', PACKAGE_PATH)
    hospitals = aggregate_hospitals(metrics)
    region = aggregate_region(hospitals)
    cross = departments_cross_table(metrics)
    mtd = make_mtd_series(metrics)

    today = {'timestamp': iso20_today(), 'summary': {'region': region, 'subregions': []}, 'hospitals': hospitals, 'departments_cross_table': cross}

    os.makedirs(OUT_DIR, exist_ok=True)
    write_json(os.path.join(OUT_DIR, 'today.json'), today)
    write_json(os.path.join(OUT_DIR, 'mtd_summary.json'), mtd)
    write_json(os.path.join(OUT_DIR, 'departments_table.json'), cross)

    print('Wrote demo/today.json, demo/mtd_summary.json, demo/departments_table.json')

if __name__ == '__main__':
    main()
