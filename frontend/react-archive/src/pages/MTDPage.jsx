import React, { useEffect, useState } from 'react'
import Filters from '../components/Filters'
import MtdKpiCards from '../components/MtdKpiCards'
import RegionTrendChart from '../components/RegionTrendChart'
import HospitalTrendChart from '../components/HospitalTrendChart'
import { Spin, Card } from 'antd'
import DeptCrossTable from '../components/DeptCrossTable'

const API_BASE = 'http://127.0.0.1:8001/api/v1'

export default function MTDPage(){
  const [loading, setLoading] = useState(true)
  const [mtd, setMtd] = useState(null)
  const [table, setTable] = useState(null)
  const [filters, setFilters] = useState({ region: null, hospital: null, department: null, start_date: null, end_date: null })

  useEffect(()=>{
    setLoading(true)
    const qs = []
    if (filters.start_date) qs.push(`start_date=${encodeURIComponent(filters.start_date)}`)
    if (filters.end_date) qs.push(`end_date=${encodeURIComponent(filters.end_date)}`)
    if (filters.region) qs.push(`region_id=${encodeURIComponent(filters.region)}`)
    if (filters.hospital) qs.push(`hospital_id=${encodeURIComponent(filters.hospital)}`)
    if (filters.department) qs.push(`department_id=${encodeURIComponent(filters.department)}`)

    // Default date range if not set: current month
    const defaultQs = qs.length > 0 ? qs : ['start_date=2023-12-01', 'end_date=2023-12-30']

    fetch(`${API_BASE}/mtd/summary?${defaultQs.join('&')}`)
      .then(r=>r.json()).then(j=>setMtd(j)).catch(()=>setMtd(null))
    fetch(`${API_BASE}/mtd/departments_table?${defaultQs.join('&')}`)
      .then(r=>r.json()).then(j=>setTable(j)).catch(()=>setTable(null))
      .finally(()=>setLoading(false))
  }, [filters])

  // Extract by_region data for KPI cards
  const byRegion = mtd?.by_region || []

  return (
    <div>
      <Filters value={filters} onChange={setFilters} showDateRange />
      {loading ? <Spin /> : (
        <div>
          <MtdKpiCards byRegion={byRegion} />
          <Card style={{ marginTop: 12 }}>
            <div style={{ marginBottom: 8, fontWeight: 600 }}>区域使用率趋势</div>
            <RegionTrendChart subregionSeries={mtd?.subregion_series || []} />
          </Card>
          <Card style={{ marginTop: 12 }}>
            <div style={{ marginBottom: 8, fontWeight: 600 }}>医院使用率趋势</div>
            <HospitalTrendChart hospitalSeries={mtd?.hospital_series || []} />
          </Card>
          <Card style={{ marginTop: 12 }}>
            <div style={{ marginBottom: 8, fontWeight: 600 }}>科室时间序列表</div>
            <DeptCrossTable table={table} />
          </Card>
        </div>
      )}
    </div>
  )
}