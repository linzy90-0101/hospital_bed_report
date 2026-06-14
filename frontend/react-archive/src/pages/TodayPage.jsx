import React, { useEffect, useState } from 'react'
import Filters from '../components/Filters'
import KpiCards from '../components/KpiCards'
import HospitalBarChart from '../components/HospitalBarChart'
import DeptCrossTable from '../components/DeptCrossTable'
import { Spin, Card } from 'antd'

const API_BASE = 'http://127.0.0.1:8001/api/v1'

export default function TodayPage() {
  const [loading, setLoading] = useState(true)
  const [data, setData] = useState(null)
  const [filters, setFilters] = useState({ region: null, hospital: null, department: null })

  useEffect(() => {
    setLoading(true)
    const qs = []
    if (filters.region) qs.push(`region_id=${encodeURIComponent(filters.region)}`)
    if (filters.hospital) qs.push(`hospital_id=${encodeURIComponent(filters.hospital)}`)
    if (filters.department) qs.push(`department_id=${encodeURIComponent(filters.department)}`)
    fetch(`${API_BASE}/today/snapshot${qs.length?('?'+qs.join('&')):''}`)
      .then(r=>r.json())
      .then(j=> setData(j))
      .catch(()=>setData(null))
      .finally(()=>setLoading(false))
  }, [filters])

  return (
    <div>
      <Filters value={filters} onChange={setFilters} />
      {loading ? <Spin /> : (
        <div>
          <KpiCards summary={data?.summary} />
          <Card style={{ marginTop: 12 }}>
            <div style={{ marginBottom: 8, fontWeight: 600 }}>Hospitals — 使用率柱状图</div>
            <HospitalBarChart hospitals={data?.hospitals || []} />
          </Card>
          <Card style={{ marginTop: 12 }}>
            <div style={{ marginBottom: 8, fontWeight: 600 }}>Departments — 可用病房交叉表</div>
            <DeptCrossTable table={data?.departments_cross_table} />
          </Card>
        </div>
      )}
    </div>
  )
}
