Hospital Bed Report — Demo

This repository contains a demo ETL + FastAPI backend and a static frontend to visualize hospital bed usage (Hong Kong sample data).

Quickstart (repo root):
- Generate demo DB and package (if source changed):
  py -3 scripts/import_data_no_pandas.py "hospital_bed_usage_data.xlsx" backend/data/demo.db
  py -3 backend/etl/aggregate_sql.py backend/data/demo.db
  py -3 scripts/gen_demo_package_sql.py backend/data/demo.db demo/data_package.json
- Serve frontend locally:
  py -3 -m http.server 8000
  Open http://localhost:8000/frontend/index.html

Notes:
- Two ETL paths provided: pandas-based and sqlite-only fallback (used for demo here).
- Aggregation logic uses latest occupancy event per bed for snapshots.
- To change repo default branch or branch protection, use GitHub Settings or the GitHub API.

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>