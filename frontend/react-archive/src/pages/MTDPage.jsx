import React, { useEffect, useState } from 'react'
import Filters from '../components/Filters'
import { Spin, Card } from 'antd'
import HospitalBarChart from '../components/HospitalBarChart'
import DeptCrossTable from '../components/DeptCrossTable'

const API_BASE = 'http://127.0.0.1:8001/api/v1'

export default function MTDPage(){
  const [loading, setLoading] = useState(true)
  const [mtd, setMtd] = useState(null)
  const [table, setTable] = useState(null)
  const [filters, setFilters] = useState({ region: null, hospital: null, department: null, start_date: null, end_date: null })

  useEffect(()=>{
    setLoading(true)
    fetch(`${API_BASE}/mtd/summary`)
      .then(r=>r.json()).then(j=>setMtd(j)).catch(()=>setMtd(null))
    fetch(`${API_BASE}/mtd/departments_table`).then(r=>r.json()).then(j=>setTable(j)).catch(()=>setTable(null)).finally(()=>setLoading(false))
  }, [filters])

  return (
    <div>
      <Filters value={filters} onChange={setFilters} showDateRange />
      {loading ? <Spin /> : (
        <div>
          <Card style={{ marginTop: 12 }}>
            <div style={{ marginBottom: 8, fontWeight: 600 }}>Region Trends</div>
            <HospitalBarChart hospitals={[]} />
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
