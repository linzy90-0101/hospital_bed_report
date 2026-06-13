# Mock Backend — Startup & Tests

This document explains how to run the local mock backend used for frontend development and how to run the tests.

Prerequisites
- Python 3.10+ (or 3.11)
- Node for frontend (if running UI)

Install dependencies

```powershell
py -3 -m pip install -r requirements.txt
py -3 -m pip install pytest
```

Run mock service (development)

```powershell
# from repo root
py -3 -m uvicorn backend.app.main:app --reload --port 8001
```

Run tests

```powershell
# from repo root
py -3 -m pytest backend/tests -q
```

Notes
- The mock service reads demo JSON files from `demo/` and returns simplified responses implementing the API contract in `openspec/changes/hospital-bed-report/api_contract.md`.
- If you edit demo JSON, restart the server (reload is enabled by uvicorn).
Additional notes

- Environment variables (optional):
	- `HBR_PORT` - port to run the mock service (default in docs: `8001` when launching manually).
	- `HBR_ALLOW_ORIGINS` - comma-separated list of allowed origins for CORS (default: `http://localhost:5173,http://127.0.0.1:5173`).
	- `DEMO_DIR` - path to demo JSON files (default: `./demo` inside repo when running from repo root).

Docker / Compose

There is a `docker-compose.demo.yml` at repo root which can build and run the backend in a container. Example:

```powershell
docker-compose -f docker-compose.demo.yml up --build
```

Curl examples

- Today snapshot (paginated):

```bash
curl "http://127.0.0.1:8001/api/v1/today/snapshot?page=1&limit=5"
```

- Today snapshot filtered by hospital:

```bash
curl "http://127.0.0.1:8001/api/v1/today/snapshot?hospital_id=九龙"
```

- MTD summary (date range required):

```bash
curl "http://127.0.0.1:8001/api/v1/mtd/summary?start_date=2026-06-01&end_date=2026-06-13&page=1&limit=10"
```

- Health check (status):

```bash
curl "http://127.0.0.1:8001/"
```

If you change demo JSON files under `demo/`, the server will reflect changes on reload (if running with `--reload`). For containerized runs, mount the `demo/` directory into the container to allow live edits.
