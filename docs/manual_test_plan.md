Manual Test Plan — Hospital Bed Report Demo

Objective:
- Validate ETL, aggregation, demo package generation, frontend rendering, and basic auth/export behavior.

Prerequisites:
- Python 3.11+ installed
- From repo root: py -3 -m pip install -r backend/requirements.txt (optional for pandas path)

Test cases:
1. ETL (sqlite path)
   - Steps:
     1. py -3 backend/etl/aggregate_sql.py backend/data/demo.db
     2. py -3 scripts/gen_demo_package_sql.py backend/data/demo.db demo/data_package.json
   - Expected: demo/data_package.json created; metrics_daily exists in DB; raw rows > 0

2. Frontend render
   - Steps:
     1. py -3 -m http.server 8000
     2. Open http://localhost:8000/frontend/index.html
   - Expected: charts render; side meta shows generated_at and counts

3. Sample checks
   - Steps: py -3 scripts/sample_checks_sql.py backend/data/demo.db
   - Expected: prints Raw occupancy rows and Aggregated occupied_beds sum

4. Auth & export (manual)
   - Steps:
     1. POST /auth/token with JSON {"username":"admin","password":"password"} to get token
     2. GET /api/export with header Authorization: Bearer <token>
   - Expected: CSV download stream; without token /api/export returns 401

Notes:
- For environments without openpyxl/pandas, use the sqlite path above or convert Excel to CSV and use CSV import script.

Test artifacts:
- Save console output for ETL and sample checks
- Screenshot of frontend rendering

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>