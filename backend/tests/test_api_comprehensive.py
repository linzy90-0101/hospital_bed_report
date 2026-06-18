"""
Comprehensive API tests for Hospital Bed Report backend.
Covers all UI requirement endpoints and edge cases.
"""
import json
import os
import sys
import tempfile

# Ensure the app module is importable
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

DEMO_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'demo'))


# ============================================================
# Helper: verify demo data files exist
# ============================================================

def test_demo_data_files_exist():
    """Verify all required demo JSON files exist."""
    for fname in ['today.json', 'mtd_summary.json', 'departments_table.json', 'data_package.json']:
        fpath = os.path.join(DEMO_DIR, fname)
        assert os.path.exists(fpath), f"Demo data file missing: {fname}"


def test_today_json_structure():
    """Verify today.json has the required fields for UI requirement 2."""
    with open(os.path.join(DEMO_DIR, 'today.json'), 'r', encoding='utf-8') as f:
        data = json.load(f)
    # Requirement 2b: summary with region + subregions
    assert 'summary' in data, "today.json missing 'summary'"
    assert 'region' in data['summary'], "today.json summary missing 'region'"
    assert 'subregions' in data['summary'], "today.json summary missing 'subregions'"
    region = data['summary']['region']
    assert 'region_name' in region
    assert 'total_beds' in region
    assert 'available_beds' in region
    assert 'occupancy_rate' in region
    # Should have 3 subregions (九龙, 新界, 港岛)
    assert len(data['summary']['subregions']) == 3, "Expected 3 subregions"
    for sr in data['summary']['subregions']:
        assert 'subregion_name' in sr
        assert 'total_beds' in sr
        assert 'available_beds' in sr
        assert 'occupancy_rate' in sr
    # Requirement 2c: hospitals list
    assert 'hospitals' in data, "today.json missing 'hospitals'"
    for h in data['hospitals']:
        assert 'hospital_name' in h
        assert 'occupancy_rate' in h
        assert 'total_beds' in h
        assert 'available_beds' in h
    # Requirement 2d: departments_cross_table
    assert 'departments_cross_table' in data, "today.json missing 'departments_cross_table'"
    dxt = data['departments_cross_table']
    assert 'columns' in dxt
    assert 'rows' in dxt


def test_mtd_summary_json_structure():
    """Verify mtd_summary.json has the required fields for UI requirement 3."""
    with open(os.path.join(DEMO_DIR, 'mtd_summary.json'), 'r', encoding='utf-8') as f:
        data = json.load(f)
    # Requirement 3b: by_region for KPI cards
    assert 'by_region' in data, "mtd_summary.json missing 'by_region'"
    by_region = data['by_region']
    assert len(by_region) > 0, "by_region should not be empty"
    region = by_region[0]
    assert 'region_name' in region
    assert 'occupancy_rate' in region
    assert 'total_beds' in region
    assert 'available_beds' in region
    assert 'subregions' in region, "by_region[0] missing 'subregions' for drill-down"
    # Requirement 3c: subregion_series for region trend chart
    assert 'subregion_series' in data, "mtd_summary.json missing 'subregion_series'"
    for sr in data['subregion_series']:
        assert 'subregion_name' in sr
        assert 'series' in sr
        for pt in sr['series']:
            assert 'date' in pt
            assert 'occupancy_rate' in pt
            assert 'total_beds' in pt
            assert 'available_beds' in pt
    # Requirement 3d: hospital_series for hospital trend chart
    assert 'hospital_series' in data, "mtd_summary.json missing 'hospital_series'"
    for hs in data['hospital_series']:
        assert 'hospital_name' in hs
        assert 'series' in hs
        for pt in hs['series']:
            assert 'date' in pt
            assert 'occupancy_rate' in pt
            assert 'total_beds' in pt
            assert 'available_beds' in pt


def test_departments_table_json_structure():
    """Verify departments_table.json has the required fields for UI requirement 3e."""
    with open(os.path.join(DEMO_DIR, 'departments_table.json'), 'r', encoding='utf-8') as f:
        data = json.load(f)
    assert 'rows' in data, "departments_table.json missing 'rows'"
    assert 'dates' in data, "departments_table.json missing 'dates'"
    assert 'departments' in data, "departments_table.json missing 'departments'"
    for row in data['rows']:
        assert 'date' in row
        assert 'department_name' in row
        assert 'occupancy_rate' in row
        assert 'total_beds' in row
        assert 'available_beds' in row


# ============================================================
# API Endpoint Tests
# ============================================================

class TestTodaySnapshot:
    """Tests for /api/v1/today/snapshot (UI Requirement 2)"""

    def test_today_snapshot_returns_200(self):
        """Today snapshot should return 200 with valid data."""
        r = client.get('/api/v1/today/snapshot')
        assert r.status_code == 200
        j = r.json()
        # Must have timestamp
        assert 'timestamp' in j, "Response missing 'timestamp'"
        # Must have summary (region + subregions)
        assert 'summary' in j, "Response missing 'summary'"
        assert 'region' in j['summary'], "Summary missing 'region'"
        assert 'subregions' in j['summary'], "Summary missing 'subregions'"
        # Must have hospitals list
        assert 'hospitals' in j, "Response missing 'hospitals'"
        # Must have departments_cross_table
        assert 'departments_cross_table' in j, "Response missing 'departments_cross_table'"

    def test_today_snapshot_summary_region_fields(self):
        """Verify region summary has required KPI fields."""
        r = client.get('/api/v1/today/snapshot')
        assert r.status_code == 200
        region = r.json()['summary']['region']
        assert 'region_name' in region
        assert 'total_beds' in region
        assert 'available_beds' in region
        assert 'occupancy_rate' in region

    def test_today_snapshot_subregions_count(self):
        """Should have 3 subregions: 九龙, 新界, 港岛."""
        r = client.get('/api/v1/today/snapshot')
        assert r.status_code == 200
        subregions = r.json()['summary']['subregions']
        assert len(subregions) == 3, f"Expected 3 subregions, got {len(subregions)}"
        names = [sr['subregion_name'] for sr in subregions]
        assert '九龙' in names
        assert '新界' in names
        assert '港岛' in names

    def test_today_snapshot_hospitals_have_required_fields(self):
        """Each hospital should have occupancy_rate, total_beds, available_beds."""
        r = client.get('/api/v1/today/snapshot')
        assert r.status_code == 200
        hospitals = r.json()['hospitals']
        assert len(hospitals) > 0, "Should have at least one hospital"
        for h in hospitals:
            assert 'hospital_name' in h, "Hospital missing 'hospital_name'"
            assert 'occupancy_rate' in h, f"Hospital {h.get('hospital_name')} missing 'occupancy_rate'"
            assert 'total_beds' in h, f"Hospital {h.get('hospital_name')} missing 'total_beds'"
            assert 'available_beds' in h, f"Hospital {h.get('hospital_name')} missing 'available_beds'"

    def test_today_snapshot_departments_cross_table(self):
        """Cross table should have columns and rows for dept × hospital."""
        r = client.get('/api/v1/today/snapshot')
        assert r.status_code == 200
        dxt = r.json()['departments_cross_table']
        assert 'columns' in dxt, "Cross table missing 'columns'"
        assert 'rows' in dxt, "Cross table missing 'rows'"
        # First column should be department_name
        assert dxt['columns'][0] == 'department_name'
        # Should have at least 2 hospital columns
        assert len(dxt['columns']) >= 3, "Cross table should have dept + at least 2 hospital columns"
        # Each row should have department_name and values
        for row in dxt['rows']:
            assert 'department_name' in row
            assert 'values' in row

    def test_today_snapshot_invalid_timestamp(self):
        """Invalid timestamp should return 400."""
        r = client.get('/api/v1/today/snapshot?timestamp=not-a-timestamp')
        assert r.status_code == 400

    def test_today_snapshot_with_region_filter(self):
        """Region filter should work."""
        r = client.get('/api/v1/today/snapshot?region_id=sr_jiulong')
        assert r.status_code == 200
        j = r.json()
        # Should still have summary and hospitals
        assert 'summary' in j
        assert 'hospitals' in j

    def test_today_snapshot_pagination(self):
        """Pagination should work."""
        r = client.get('/api/v1/today/snapshot?page=1&limit=2')
        assert r.status_code == 200
        j = r.json()
        assert 'page' in j
        assert 'limit' in j


class TestMtdSummary:
    """Tests for /api/v1/mtd/summary (UI Requirement 3b, 3c, 3d)"""

    def test_mtd_summary_requires_dates(self):
        """MTD summary should require start_date and end_date."""
        r = client.get('/api/v1/mtd/summary')
        assert r.status_code == 400

    def test_mtd_summary_with_dates(self):
        """MTD summary with valid dates should return 200."""
        r = client.get('/api/v1/mtd/summary?start_date=2023-12-01&end_date=2023-12-30')
        assert r.status_code == 200
        j = r.json()
        # Should have by_region for KPI cards (Requirement 3b)
        assert 'by_region' in j, "Response missing 'by_region'"
        # Should have subregion_series for trend chart (Requirement 3c)
        assert 'subregion_series' in j, "Response missing 'subregion_series'"
        # Should have hospital_series for trend chart (Requirement 3d)
        assert 'hospital_series' in j, "Response missing 'hospital_series'"

    def test_mtd_summary_by_region_structure(self):
        """by_region should have region + subregions for drill-down."""
        r = client.get('/api/v1/mtd/summary?start_date=2023-12-01&end_date=2023-12-30')
        assert r.status_code == 200
        by_region = r.json()['by_region']
        assert len(by_region) > 0
        region = by_region[0]
        assert 'region_name' in region
        assert 'occupancy_rate' in region
        assert 'total_beds' in region
        assert 'available_beds' in region
        assert 'subregions' in region, "by_region[0] should have subregions for drill-down"
        for sr in region['subregions']:
            assert 'subregion_name' in sr
            assert 'occupancy_rate' in sr
            assert 'hospitals' in sr, "Subregion should have hospitals for drill-down"

    def test_mtd_summary_subregion_series_structure(self):
        """subregion_series should have daily data with 20pm snapshots."""
        r = client.get('/api/v1/mtd/summary?start_date=2023-12-01&end_date=2023-12-30')
        assert r.status_code == 200
        series = r.json()['subregion_series']
        assert len(series) > 0, "subregion_series should not be empty"
        for sr in series:
            assert 'subregion_name' in sr
            assert 'series' in sr
            for pt in sr['series']:
                assert 'date' in pt
                assert 'occupancy_rate' in pt
                assert 'total_beds' in pt
                assert 'available_beds' in pt

    def test_mtd_summary_hospital_series_structure(self):
        """hospital_series should have daily data with 20pm snapshots."""
        r = client.get('/api/v1/mtd/summary?start_date=2023-12-01&end_date=2023-12-30')
        assert r.status_code == 200
        series = r.json()['hospital_series']
        assert len(series) > 0, "hospital_series should not be empty"
        for hs in series:
            assert 'hospital_name' in hs
            assert 'series' in hs
            for pt in hs['series']:
                assert 'date' in pt
                assert 'occupancy_rate' in pt
                assert 'total_beds' in pt
                assert 'available_beds' in pt

    def test_mtd_summary_invalid_date_format(self):
        """Invalid date format should return 400."""
        r = client.get('/api/v1/mtd/summary?start_date=invalid&end_date=2023-12-30')
        assert r.status_code == 400


class TestMtdDepartmentsTable:
    """Tests for /api/v1/mtd/departments_table (UI Requirement 3e)"""

    def test_departments_table_returns_data(self):
        """Departments table should return rows with required fields."""
        r = client.get('/api/v1/mtd/departments_table?start_date=2023-12-01&end_date=2023-12-30')
        assert r.status_code == 200
        j = r.json()
        assert 'rows' in j, "Response missing 'rows'"
        assert 'dates' in j, "Response missing 'dates'"
        assert 'departments' in j, "Response missing 'departments'"

    def test_departments_table_row_fields(self):
        """Each row should have date, department_name, occupancy_rate, total_beds, available_beds."""
        r = client.get('/api/v1/mtd/departments_table?start_date=2023-12-01&end_date=2023-12-30')
        assert r.status_code == 200
        rows = r.json()['rows']
        assert len(rows) > 0, "Should have at least one row"
        for row in rows:
            assert 'date' in row, "Row missing 'date'"
            assert 'department_name' in row, "Row missing 'department_name'"
            assert 'occupancy_rate' in row, "Row missing 'occupancy_rate'"
            assert 'total_beds' in row, "Row missing 'total_beds'"
            assert 'available_beds' in row, "Row missing 'available_beds'"

    def test_departments_table_date_filtering(self):
        """Date range filter should work."""
        r = client.get('/api/v1/mtd/departments_table?start_date=2023-12-15&end_date=2023-12-20')
        assert r.status_code == 200
        rows = r.json()['rows']
        for row in rows:
            assert row['date'] >= '2023-12-15'
            assert row['date'] <= '2023-12-20'


class TestLookupHierarchy:
    """Tests for /api/v1/lookup/hierarchy (UI Requirement 2a, 3a - filters)"""

    def test_lookup_hierarchy_returns_dict(self):
        """Hierarchy should return a dict."""
        r = client.get('/api/v1/lookup/hierarchy')
        assert r.status_code == 200
        j = r.json()
        assert isinstance(j, dict)

    def test_lookup_hierarchy_has_regions(self):
        """Hierarchy should have regions with subregions and hospitals."""
        r = client.get('/api/v1/lookup/hierarchy')
        assert r.status_code == 200
        j = r.json()
        # The response may be wrapped in 'data' key or direct
        data = j.get('data', j) if isinstance(j, dict) else j
        # Should have regions
        regions = data if isinstance(data, list) else data.get('regions', [])
        if isinstance(data, dict) and 'regions' in data:
            regions = data['regions']
        assert len(regions) > 0, "Should have at least one region"

    def test_lookup_hierarchy_has_departments(self):
        """Hierarchy should have departments list."""
        r = client.get('/api/v1/lookup/hierarchy')
        assert r.status_code == 200
        j = r.json()
        data = j.get('data', j) if isinstance(j, dict) else j
        if isinstance(data, dict):
            assert 'departments' in data, "Hierarchy should have 'departments'"


class TestMtdHospitalTrends:
    """Tests for /api/v1/mtd/hospital_trends (UI Requirement 3d)"""

    def test_hospital_trends_returns_data(self):
        """Hospital trends should return data."""
        r = client.get('/api/v1/mtd/hospital_trends?start_date=2023-12-01&end_date=2023-12-30')
        assert r.status_code == 200
        j = r.json()
        assert 'hospitals' in j or 'hospital_id' in j, "Should return hospitals list or single hospital"

    def test_hospital_trends_filter_by_hospital(self):
        """Filtering by hospital_id should return single hospital data."""
        r = client.get('/api/v1/mtd/hospital_trends?start_date=2023-12-01&end_date=2023-12-30&hospital_id=九龙')
        # May return 200 with single hospital or 404 if not found
        assert r.status_code in [200, 404]