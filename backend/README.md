Demo backend (FastAPI)

Quick start (local, without Docker):

1. Create virtualenv and install requirements:

   python -m venv .venv
   .\.venv\Scripts\activate
   pip install -r requirements.txt

2. Import sample data:

   python etl\import_data.py ..\hospital_bed_usage_data.xlsx ..\data\demo.db

3. Run the app:

   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

Notes:
- Demo uses SQLite at backend/data/demo.db by default.
- For Docker demo: docker-compose -f ../docker-compose.demo.yml up --build
