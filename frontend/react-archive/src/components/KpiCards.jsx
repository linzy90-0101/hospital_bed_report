import React from 'react'
import { Row, Col, Card } from 'antd'

export default function KpiCards({ summary }){
  const region = summary?.region
  const subregions = summary?.subregions || []

  return (
    <Row gutter={12} style={{ marginTop: 12 }}>
      <Col span={6}>
        <Card>
          <div style={{ fontSize:12, color:'#666' }}>{region?.region_name || '香港'}</div>
          <div style={{ fontSize:20, fontWeight:700 }}>{region ? `${region.occupancy_rate}%` : 'N/A'}</div>
          <div style={{ fontSize:12 }}>{region ? `总病房: ${region.total_beds} • 空床: ${region.available_beds}` : ''}</div>
        </Card>
      </Col>
      {subregions.map((sr) => (
        <Col span={6} key={sr.subregion_id || sr.subregion_name}>
          <Card>
            <div style={{ fontSize:12, color:'#666' }}>{sr.subregion_name}</div>
            <div style={{ fontSize:20, fontWeight:700 }}>{sr.occupancy_rate !== undefined ? `${sr.occupancy_rate}%` : 'N/A'}</div>
            <div style={{ fontSize:12 }}>{sr.total_beds !== undefined ? `总病房: ${sr.total_beds} • 空床: ${sr.available_beds}` : ''}</div>
          </Card>
        </Col>
      ))}
    </Row>
  )
}