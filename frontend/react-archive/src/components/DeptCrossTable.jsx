import React from 'react'
import { Table } from 'antd'

export default function DeptCrossTable({ table }){
  if(!table) return null
  const hospitals = (table.columns || []).slice(1)
  const columns = [
    { title: '科室', dataIndex: 'department_name', key: 'department_name' },
    ...hospitals.map(h=>({ title: h, dataIndex: ['values', h], key: h, render: (v)=>v }))
  ]
  const data = (table.rows || []).map((r,idx)=>({ key: idx, department_name: r.department_name, values: r.values }))
  return <Table columns={columns} dataSource={data} pagination={false} />
}
