import React from 'react'
import { Row, Col, Card } from 'antd'

export default function KpiCards({ summary }){
  const region = summary?.region
  return (
    <Row gutter={12} style={{ marginTop: 12 }}>
      <Col span={8}>
        <Card>
          <div style={{ fontSize:12, color:'#666' }}>Region</div>
          <div style={{ fontSize:20, fontWeight:700 }}>{region? `${region.occupancy_rate}%` : 'N/A'}</div>
          <div style={{ fontSize:12 }}>{region? `总病房: ${region.total_beds} • 空床: ${region.available_beds}` : ''}</div>
        </Card>
      </Col>
      <Col span={8}>
        <Card>
          <div style={{ fontSize:12, color:'#666' }}>子区域 A</div>
          <div style={{ fontSize:20, fontWeight:700 }}>—</div>
          <div style={{ fontSize:12 }}>—</div>
        </Card>
      </Col>
      <Col span={8}>
        <Card>
          <div style={{ fontSize:12, color:'#666' }}>子区域 B</div>
          <div style={{ fontSize:20, fontWeight:700 }}>—</div>
          <div style={{ fontSize:12 }}>—</div>
        </Card>
      </Col>
    </Row>
  )
}
