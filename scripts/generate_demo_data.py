#!/usr/bin/env python3
"""Generate demo data files with multiple hospitals per region."""
import json
import os
import math

DEMO_DIR = os.path.join(os.path.dirname(__file__), '..', 'demo')

# ============================================================
# HOSPITAL DEFINITIONS
# ============================================================
HOSPITALS = {
    'sr_gangdao': [
        {'hospital_id': 'hosp_qmh', 'hospital_name': '玛丽医院', 'total_beds': 18000, 'available_beds': 420, 'occupied_beds': 17580, 'occupancy_rate': 97.67},
        {'hospital_id': 'hosp_pyn', 'hospital_name': '东区尤德夫人那打素医院', 'total_beds': 14000, 'available_beds': 350, 'occupied_beds': 13650, 'occupancy_rate': 97.50},
        {'hospital_id': 'hosp_ruttonjee', 'hospital_name': '律敦治医院', 'total_beds': 8282, 'available_beds': 204, 'occupied_beds': 8078, 'occupancy_rate': 97.54},
        {'hospital_id': 'hosp_gh', 'hospital_name': '葛量洪医院', 'total_beds': 6000, 'available_beds': 150, 'occupied_beds': 5850, 'occupancy_rate': 97.50},
    ],
    'sr_jiulong': [
        {'hospital_id': 'hosp_qeh', 'hospital_name': '伊丽莎白医院', 'total_beds': 18000, 'available_beds': 450, 'occupied_beds': 17550, 'occupancy_rate': 97.50},
        {'hospital_id': 'hosp_uch', 'hospital_name': '基督教联合医院', 'total_beds': 12000, 'available_beds': 320, 'occupied_beds': 11680, 'occupancy_rate': 97.33},
        {'hospital_id': 'hosp_kwh', 'hospital_name': '广华医院', 'total_beds': 9634, 'available_beds': 260, 'occupied_beds': 9374, 'occupancy_rate': 97.30},
        {'hospital_id': 'hosp_kh', 'hospital_name': '九龙医院', 'total_beds': 8000, 'available_beds': 200, 'occupied_beds': 7800, 'occupancy_rate': 97.50},
        {'hospital_id': 'hosp_pmh', 'hospital_name': '玛嘉烈医院', 'total_beds': 9000, 'available_beds': 250, 'occupied_beds': 8750, 'occupancy_rate': 97.22},
    ],
    'sr_xinjie': [
        {'hospital_id': 'hosp_pwh', 'hospital_name': '威尔斯亲王医院', 'total_beds': 16000, 'available_beds': 550, 'occupied_beds': 15450, 'occupancy_rate': 96.56},
        {'hospital_id': 'hosp_tmh', 'hospital_name': '屯门医院', 'total_beds': 14000, 'available_beds': 500, 'occupied_beds': 13500, 'occupancy_rate': 96.43},
        {'hospital_id': 'hosp_ndh', 'hospital_name': '北区医院', 'total_beds': 9630, 'available_beds': 354, 'occupied_beds': 9276, 'occupancy_rate': 96.32},
        {'hospital_id': 'hosp_tpnh', 'hospital_name': '大埔那打素医院', 'total_beds': 7000, 'available_beds': 180, 'occupied_beds': 6820, 'occupancy_rate': 97.43},
    ],
}

SUBREGIONS = [
    {'subregion_id': 'sr_jiulong', 'subregion_name': '九龙'},
    {'subregion_id': 'sr_xinjie', 'subregion_name': '新界'},
    {'subregion_id': 'sr_gangdao', 'subregion_name': '港岛'},
]

DEPARTMENTS = [
    '儿科', '内科', '外科', '妇产科', '康复科',
    '心胸外科', '泌尿科', '皮肤科', '眼科',
    '神经外科', '精神科', '老年科', '耳鼻喉科',
    '重症监护科', '骨科'
]

# Department available beds distribution per hospital
# Format: { hospital_id: { dept_name: available_beds } }
DEPT_AVAILABLE = {
    # 港岛区
    'hosp_qmh': {'内科': 250, '精神科': 100, '外科': 70},
    'hosp_pyn': {'内科': 180, '康复科': 100, '儿科': 70},
    'hosp_ruttonjee': {'内科': 120, '骨科': 84},
    'hosp_gh': {'内科': 80, '老年科': 70},
    # 九龙区
    'hosp_qeh': {'内科': 280, '外科': 100, '精神科': 70},
    'hosp_uch': {'内科': 180, '妇产科': 90, '儿科': 50},
    'hosp_kwh': {'内科': 150, '骨科': 110},
    'hosp_kh': {'内科': 100, '康复科': 100},
    'hosp_pmh': {'内科': 120, '外科': 80, '精神科': 50},
    # 新界区
    'hosp_pwh': {'内科': 300, '外科': 150, '精神科': 100},
    'hosp_tmh': {'内科': 280, '康复科': 130, '老年科': 90},
    'hosp_ndh': {'内科': 200, '儿科': 154},
    'hosp_tpnh': {'内科': 100, '老年科': 80},
}

# Department total beds distribution per hospital (approximate ratios)
DEPT_TOTAL_RATIO = {
    '内科': 0.30, '外科': 0.15, '儿科': 0.08, '妇产科': 0.07,
    '康复科': 0.08, '精神科': 0.06, '骨科': 0.06, '老年科': 0.05,
    '心胸外科': 0.04, '重症监护科': 0.03, '神经外科': 0.03,
    '泌尿科': 0.02, '皮肤科': 0.01, '眼科': 0.01, '耳鼻喉科': 0.01,
}


def generate_today_json():
    """Generate today.json with multiple hospitals per region."""
    all_hospitals = []
    for sr_id, hosps in HOSPITALS.items():
        for h in hosps:
            h_copy = dict(h)
            h_copy['subregion_id'] = sr_id
            all_hospitals.append(h_copy)

    # Build departments cross table
    all_hospital_ids = [h['hospital_id'] for h in all_hospitals]
    all_hospital_names = {h['hospital_id']: h['hospital_name'] for h in all_hospitals}

    columns = ['department_name'] + all_hospital_ids
    column_labels = {h['hospital_id']: h['hospital_name'] for h in all_hospitals}

    rows = []
    for dept in DEPARTMENTS:
        values = {}
        for h in all_hospitals:
            hid = h['hospital_id']
            avail = DEPT_AVAILABLE.get(hid, {}).get(dept, 0)
            values[hid] = avail
        rows.append({'department_name': dept, 'values': values})

    # Build hospital_departments for per-department occupancy data
    hospital_departments = []
    for h in all_hospitals:
        hid = h['hospital_id']
        total_beds = h['total_beds']
        available_beds = h['available_beds']
        dept_list = []
        remaining_total = total_beds
        remaining_avail = available_beds
        for i, dept in enumerate(DEPARTMENTS):
            if i < len(DEPARTMENTS) - 1:
                ratio = DEPT_TOTAL_RATIO.get(dept, 0.01)
                dept_total = int(total_beds * ratio)
                dept_avail = DEPT_AVAILABLE.get(hid, {}).get(dept, 0)
                dept_occupied = max(dept_total - dept_avail, 0)
                dept_rate = round(dept_occupied / dept_total * 100, 2) if dept_total > 0 else 0
                remaining_total -= dept_total
                remaining_avail -= dept_avail
            else:
                # Last department gets the remainder
                dept_total = max(remaining_total, 0)
                dept_avail = max(remaining_avail, 0)
                dept_occupied = max(dept_total - dept_avail, 0)
                dept_rate = round(dept_occupied / dept_total * 100, 2) if dept_total > 0 else 0
            dept_list.append({
                'department_name': dept,
                'total_beds': dept_total,
                'available_beds': dept_avail,
                'occupied_beds': dept_occupied,
                'occupancy_rate': dept_rate
            })
        hospital_departments.append({
            'hospital_id': hid,
            'hospital_name': h['hospital_name'],
            'departments': dept_list
        })

    # Summary data (same totals as before)
    data = {
        'timestamp': '2026-06-13T20:00:00+08:00',
        'summary': {
            'region': {
                'region_id': 'hk',
                'region_name': '香港',
                'total_beds': 119546,
                'available_beds': 3408,
                'occupied_beds': 116138,
                'occupancy_rate': 97.15
            },
            'subregions': [
                {
                    'subregion_id': 'sr_jiulong',
                    'subregion_name': '九龙',
                    'total_beds': 39634,
                    'available_beds': 1030,
                    'occupied_beds': 38604,
                    'occupancy_rate': 97.4
                },
                {
                    'subregion_id': 'sr_xinjie',
                    'subregion_name': '新界',
                    'total_beds': 39630,
                    'available_beds': 1404,
                    'occupied_beds': 38226,
                    'occupancy_rate': 96.46
                },
                {
                    'subregion_id': 'sr_gangdao',
                    'subregion_name': '港岛',
                    'total_beds': 40282,
                    'available_beds': 974,
                    'occupied_beds': 39308,
                    'occupancy_rate': 97.58
                }
            ]
        },
        'hospitals': all_hospitals,
        'departments_cross_table': {
            'columns': columns,
            'column_labels': column_labels,
            'rows': rows
        },
        'hospital_departments': hospital_departments
    }
    return data


def generate_mtd_summary_json():
    """Generate mtd_summary.json with hospital_series for each hospital."""
    # Base dates
    dates = [f'2023-12-{d:02d}' for d in range(1, 31)]

    # Base series (HK overall)
    base_series = []
    for i, date in enumerate(dates):
        avail = 3500 - int(80 * math.sin(i * 0.3)) - (i % 5) * 10
        occ = 119546 - avail
        rate = round(occ / 119546 * 100, 2)
        base_series.append({
            'date': date,
            'total_beds': 119546,
            'available_beds': avail,
            'occupied_beds': occ,
            'occupancy_rate': rate
        })

    # Subregion series (same as before)
    subregion_series = [
        {
            'subregion_id': 'hk',
            'subregion_name': '香港',
            'series': base_series
        },
    ]

    # Per-subregion series
    sr_configs = [
        ('sr_jiulong', '九龙', 39634, 97.4),
        ('sr_xinjie', '新界', 39630, 96.46),
        ('sr_gangdao', '港岛', 40282, 97.58),
    ]
    for sr_id, sr_name, total, base_rate in sr_configs:
        sr_series = []
        for i, date in enumerate(dates):
            avail = int(total * (1 - base_rate / 100)) + int(30 * math.sin(i * 0.4 + hash(sr_id) % 10))
            avail = max(avail, 0)
            occ = total - avail
            rate = round(occ / total * 100, 2)
            sr_series.append({
                'date': date,
                'total_beds': total,
                'available_beds': avail,
                'occupied_beds': occ,
                'occupancy_rate': rate
            })
        subregion_series.append({
            'subregion_id': sr_id,
            'subregion_name': sr_name,
            'series': sr_series
        })

    # Hospital series
    hospital_series = []
    all_hospitals = []
    for sr_id, hosps in HOSPITALS.items():
        all_hospitals.extend(hosps)

    for h in all_hospitals:
        hid = h['hospital_id']
        hname = h['hospital_name']
        total = h['total_beds']
        base_rate = h['occupancy_rate']
        h_series = []
        for i, date in enumerate(dates):
            avail = int(total * (1 - base_rate / 100)) + int(20 * math.sin(i * 0.5 + hash(hid) % 10))
            avail = max(avail, 0)
            occ = total - avail
            rate = round(occ / total * 100, 2)
            h_series.append({
                'date': date,
                'total_beds': total,
                'available_beds': avail,
                'occupied_beds': occ,
                'occupancy_rate': rate
            })
        hospital_series.append({
            'hospital_id': hid,
            'hospital_name': hname,
            'series': h_series
        })

    # by_region with hospitals nested
    by_region = [{
        'region_id': 'hk',
        'region_name': '香港',
        'total_beds': 119546,
        'available_beds': 3408,
        'occupied_beds': 116138,
        'occupancy_rate': 97.15,
        'subregions': [
            {
                'subregion_id': 'sr_jiulong',
                'subregion_name': '九龙',
                'total_beds': 39634,
                'available_beds': 1030,
                'occupied_beds': 38604,
                'occupancy_rate': 97.4,
                'hospitals': [dict(h) for h in HOSPITALS['sr_jiulong']]
            },
            {
                'subregion_id': 'sr_xinjie',
                'subregion_name': '新界',
                'total_beds': 39630,
                'available_beds': 1404,
                'occupied_beds': 38226,
                'occupancy_rate': 96.46,
                'hospitals': [dict(h) for h in HOSPITALS['sr_xinjie']]
            },
            {
                'subregion_id': 'sr_gangdao',
                'subregion_name': '港岛',
                'total_beds': 40282,
                'available_beds': 974,
                'occupied_beds': 39308,
                'occupancy_rate': 97.58,
                'hospitals': [dict(h) for h in HOSPITALS['sr_gangdao']]
            }
        ]
    }]

    data = {
        'start_date': '2023-12-01',
        'end_date': '2023-12-30',
        'unit': 'daily_snapshot_20pm',
        'series': base_series,
        'subregion_series': subregion_series[1:],  # exclude the hk overall one, keep subregions
        'hospital_series': hospital_series,
        'by_region': by_region
    }
    return data


def generate_departments_table_json():
    """Generate departments_table.json with columns for each hospital."""
    all_hospitals = []
    for sr_id, hosps in HOSPITALS.items():
        all_hospitals.extend(hosps)

    columns = ['department_name'] + [h['hospital_id'] for h in all_hospitals]

    rows = []
    for dept in DEPARTMENTS:
        values = {}
        for h in all_hospitals:
            hid = h['hospital_id']
            avail = DEPT_AVAILABLE.get(hid, {}).get(dept, 0)
            values[hid] = avail
        rows.append({'department_name': dept, 'values': values})

    data = {
        'columns': columns,
        'rows': rows
    }
    return data


def generate_master_data_dictionary():
    """Generate master_data_dictionary.json with new hospital hierarchy."""
    data = {
        'regions': [{
            'region_id': 'hk',
            'region_name': '香港',
            'subregions': [
                {
                    'subregion_id': 'sr_xinjie',
                    'subregion_name': '新界',
                    'hospitals': [
                        {'hospital_id': h['hospital_id'], 'hospital_name': h['hospital_name']}
                        for h in HOSPITALS['sr_xinjie']
                    ]
                },
                {
                    'subregion_id': 'sr_gangdao',
                    'subregion_name': '港岛',
                    'hospitals': [
                        {'hospital_id': h['hospital_id'], 'hospital_name': h['hospital_name']}
                        for h in HOSPITALS['sr_gangdao']
                    ]
                },
                {
                    'subregion_id': 'sr_jiulong',
                    'subregion_name': '九龙',
                    'hospitals': [
                        {'hospital_id': h['hospital_id'], 'hospital_name': h['hospital_name']}
                        for h in HOSPITALS['sr_jiulong']
                    ]
                }
            ]
        }],
        'departments': [
            {'department_id': f'dept_{i+1}', 'department_name': name}
            for i, name in enumerate(DEPARTMENTS)
        ]
    }
    return data


def main():
    os.makedirs(DEMO_DIR, exist_ok=True)

    # Generate today.json
    today_data = generate_today_json()
    with open(os.path.join(DEMO_DIR, 'today.json'), 'w', encoding='utf-8') as f:
        json.dump(today_data, f, ensure_ascii=False, indent=2)
    print(f"Generated today.json")

    # Generate mtd_summary.json
    mtd_data = generate_mtd_summary_json()
    with open(os.path.join(DEMO_DIR, 'mtd_summary.json'), 'w', encoding='utf-8') as f:
        json.dump(mtd_data, f, ensure_ascii=False, indent=2)
    print(f"Generated mtd_summary.json")

    # Generate departments_table.json
    dept_data = generate_departments_table_json()
    with open(os.path.join(DEMO_DIR, 'departments_table.json'), 'w', encoding='utf-8') as f:
        json.dump(dept_data, f, ensure_ascii=False, indent=2)
    print(f"Generated departments_table.json")

    # Generate master_data_dictionary.json
    md_data = generate_master_data_dictionary()
    openspec_dir = os.path.join(os.path.dirname(__file__), '..', 'openspec', 'changes', 'hospital-bed-report')
    os.makedirs(openspec_dir, exist_ok=True)
    with open(os.path.join(openspec_dir, 'master_data_dictionary.json'), 'w', encoding='utf-8') as f:
        json.dump(md_data, f, ensure_ascii=False, indent=2)
    print(f"Generated master_data_dictionary.json")

    print("Done! All demo data files generated.")


if __name__ == '__main__':
    main()