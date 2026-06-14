import React, { useEffect, useState } from 'react'
import { Row, Col, Select, DatePicker, Button } from 'antd'
const { Option } = Select
const { RangePicker } = DatePicker

const API_BASE = 'http://127.0.0.1:8001/api/v1'

export default function Filters({ value={}, onChange=()=>{}, showDateRange=false }){
  const [hierarchy, setHierarchy] = useState(null)

  useEffect(() => {
    fetch(`${API_BASE}/lookup/hierarchy`)
      .then(r => r.json())
      .then(data => setHierarchy(data))
      .catch(() => setHierarchy(null))
  }, [])

  // Build data structures from hierarchy
  const regions = hierarchy?.regions || []
  const departments = hierarchy?.departments || []

  // Flatten subregions with their parent region reference
  const allSubregions = regions.flatMap(r =>
    (r.subregions || []).map(sr => ({
      ...sr,
      region_id: r.region_id,
      region_name: r.region_name
    }))
  )

  // Flatten all hospitals with their subregion reference
  const allHospitals = allSubregions.flatMap(sr =>
    (sr.hospitals || []).map(h => ({
      ...h,
      subregion_id: sr.subregion_id,
      region_id: sr.region_id
    }))
  )

  // Determine which hospitals to show based on selected region
  let filteredHospitals = allHospitals
  if (value.region) {
    const isTopRegion = regions.some(r => r.region_id === value.region)
    if (isTopRegion) {
      filteredHospitals = allHospitals.filter(h => h.region_id === value.region)
    } else {
      filteredHospitals = allHospitals.filter(h => h.subregion_id === value.region)
    }
  }

  // Handler that resets downstream filters on change
  const set = (patch) => {
    if (patch.region !== undefined && patch.region !== value.region) {
      onChange({ ...value, ...patch, hospital: null, department: null })
    } else if (patch.hospital !== undefined && patch.hospital !== value.hospital) {
      onChange({ ...value, ...patch, department: null })
    } else {
      onChange({ ...value, ...patch })
    }
  }

  return (
    <Row gutter={12} style={{ marginBottom: 12 }} align="middle">
      <Col>
        <Select
          style={{ width: 160 }}
          placeholder="区域"
          value={value.region || undefined}
          onChange={(v) => set({ region: v })}
          allowClear
        >
          <Option value={null}>全部区域</Option>
          {regions.map(r => (
            <Option key={r.region_id} value={r.region_id}>{r.region_name}</Option>
          ))}
          {allSubregions.map(sr => (
            <Option key={sr.subregion_id} value={sr.subregion_id}>
              &nbsp;&nbsp;{sr.region_name} › {sr.subregion_name}
            </Option>
          ))}
        </Select>
      </Col>
      <Col>
        <Select
          style={{ width: 200 }}
          placeholder="医院"
          value={value.hospital || undefined}
          onChange={(v) => set({ hospital: v })}
          allowClear
        >
          <Option value={null}>全部医院</Option>
          {filteredHospitals.map(h => (
            <Option key={h.hospital_id} value={h.hospital_id}>{h.hospital_name}</Option>
          ))}
        </Select>
      </Col>
      <Col>
        <Select
          style={{ width: 200 }}
          placeholder="科室"
          value={value.department || undefined}
          onChange={(v) => set({ department: v })}
          allowClear
        >
          <Option value={null}>全部科室</Option>
          {departments.map(d => (
            <Option key={d.department_id} value={d.department_name}>{d.department_name}</Option>
          ))}
        </Select>
      </Col>
      {showDateRange && (
        <Col>
          <RangePicker onChange={(dates, strs) => set({ start_date: strs[0], end_date: strs[1] })} />
        </Col>
      )}
      <Col>
        <Button onClick={() => onChange({})}>重置</Button>
      </Col>
    </Row>
  )
}