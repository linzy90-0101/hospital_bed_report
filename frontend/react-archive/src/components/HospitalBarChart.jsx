import React, { useEffect, useRef } from 'react'
import * as echarts from 'echarts'

export default function HospitalBarChart({ hospitals=[] }){
  const ref = useRef(null)

  useEffect(()=>{
    if(!ref.current) return
    const chart = echarts.init(ref.current)
    const names = hospitals.map(h=>h.hospital_name)
    const values = hospitals.map(h=>h.occupancy_rate)
    const totals = hospitals.map(h=>h.total_beds)
    const avail = hospitals.map(h=>h.available_beds)
    const option = {
      tooltip: { formatter: params => {
        const i = params.dataIndex
        return `${names[i]}<br/>使用率: ${values[i]}%<br/>总床: ${totals[i]} • 空床: ${avail[i]}`
      }},
      xAxis: { type:'category', data: names },
      yAxis: { type:'value', axisLabel:{ formatter: '{value} %' } },
      series: [{ type:'bar', data: values, itemStyle:{ color:'#0b5fff' } }]
    }
    chart.setOption(option)
    const resize = ()=>chart.resize()
    window.addEventListener('resize', resize)
    return ()=>{ window.removeEventListener('resize', resize); chart.dispose() }
  }, [hospitals])

  return <div ref={ref} style={{ height:360, width:'100%' }} />
}
