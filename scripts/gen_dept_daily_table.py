"""Generate departments_table.json with per-day, per-department, per-hospital data for MTD page.
Each row: date, department_id, department_name, hospital_id, hospital_name, total_beds, available_beds, occupied_beds, occupancy_rate
"""
import json
import os
import random

random.seed(42)

DEPARTMENTS = [
    ("dept_1", "皮肤科"), ("dept_2", "眼科"), ("dept_3", "耳鼻喉科"), ("dept_4", "妇产科"),
    ("dept_5", "外科"), ("dept_6", "康复科"), ("dept_7", "老年科"), ("dept_8", "精神科"),
    ("dept_9", "心胸外科"), ("dept_10", "重症监护科"), ("dept_11", "泌尿科"), ("dept_12", "儿科"),
    ("dept_13", "神经外科"), ("dept_14", "内科"), ("dept_15", "骨科")
]

DEPT_TOTAL_BEDS = {
    "dept_1": 3000, "dept_2": 3800, "dept_3": 3200, "dept_4": 7500,
    "dept_5": 18000, "dept_6": 12000, "dept_7": 10000, "dept_8": 8500,
    "dept_9": 5500, "dept_10": 4500, "dept_11": 4200, "dept_12": 8500,
    "dept_13": 5000, "dept_14": 28000, "dept_15": 9500
}

# Hospital allocation ratios (proportion of total beds per department)
# hosp_1 (新界) ~33%, hosp_2 (港岛) ~34%, hosp_3 (九龙) ~33%
HOSPITALS = [
    ("hosp_1", "新界", 0.33),
    ("hosp_2", "港岛", 0.34),
    ("hosp_3", "九龙", 0.33)
]

dates = [f"2023-12-{d:02d}" for d in range(1, 31)]

rows = []
for date in dates:
    for dept_id, dept_name in DEPARTMENTS:
        total_all = DEPT_TOTAL_BEDS[dept_id]
        for hosp_id, hosp_name, ratio in HOSPITALS:
            total = int(total_all * ratio)
            if total == 0:
                total = total_all  # fallback
            # Simulate slight daily variation in available beds (2-8% of total)
            avail_pct = random.uniform(0.02, 0.08)
            available = int(total * avail_pct)
            occupied = total - available
            rate = round(occupied / total * 100, 2) if total > 0 else 0
            rows.append({
                "date": date,
                "department_id": dept_id,
                "department_name": dept_name,
                "hospital_id": hosp_id,
                "hospital_name": hosp_name,
                "total_beds": total,
                "available_beds": available,
                "occupied_beds": occupied,
                "occupancy_rate": rate
            })

dept_names = [name for _, name in DEPARTMENTS]
result = {
    "dates": dates,
    "departments": dept_names,
    "rows": rows
}

out_path = os.path.join(os.path.dirname(__file__), '..', 'demo', 'departments_table.json')
with open(out_path, 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=2)

print(f"Generated {len(rows)} rows for {len(dates)} dates × {len(DEPARTMENTS)} departments × {len(HOSPITALS)} hospitals")
print(f"Written to {os.path.abspath(out_path)}")