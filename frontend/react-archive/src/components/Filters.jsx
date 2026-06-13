import React from 'react'
import { Row, Col, Select, DatePicker, Button } from 'antd'
const { Option } = Select
const { RangePicker } = DatePicker

export default function Filters({ value={}, onChange=()=>{}, showDateRange=false }){
  const set = (patch) => onChange({...value, ...patch})

  return (
    <Row gutter={12} style={{ marginBottom: 12 }} align="middle">
      <Col>
        <Select style={{ width: 160 }} placeholder="区域" value={value.region} onChange={(v)=>set({region:v})}>
          <Option value={null}>All</Option>
          <Option value="hk">香港</Option>
        </Select>
      </Col>
      <Col>
        <Select style={{ width: 200 }} placeholder="医院" value={value.hospital} onChange={(v)=>set({hospital:v})}>
          <Option value={null}>All hospitals</Option>
          <Option value="九龙">九龙</Option>
          <Option value="港岛">港岛</Option>
          <Option value="新界">新界</Option>
        </Select>
      </Col>
      <Col>
        <Select style={{ width: 200 }} placeholder="科室" value={value.department} onChange={(v)=>set({department:v})}>
          <Option value={null}>All departments</Option>
        </Select>
      </Col>
      {showDateRange && (
        <Col>
          <RangePicker onChange={(dates, strs)=>set({start_date: strs[0], end_date: strs[1]})} />
        </Col>
      )}
      <Col>
        <Button onClick={()=>onChange({})}>Reset</Button>
      </Col>
    </Row>
  )
}
