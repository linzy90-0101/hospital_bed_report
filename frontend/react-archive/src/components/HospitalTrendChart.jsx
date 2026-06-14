import React, { useEffect, useRef } from 'react'
import * as echarts from 'echarts'

/**
 * Hospital occupancy rate trend line chart.
 * Shows all hospitals' occupancy rate over time (daily, 20pm snapshot).
 * Tooltip shows: date, occupancy_rate, total_beds, available_beds.
 *
 * Props:
 *   hospitalSeries: array of { hospital_id, hospital_name, series: [{date, total_beds, available_beds, occupancy_rate}] }
 */
export default function HospitalTrendChart({ hospitalSeries = [] }) {
  const ref = useRef(null)

  useEffect(() => {
    if (!ref.current || hospitalSeries.length === 0) return
    const chart = echarts.init(ref.current)

    // Use dates from the first series as x-axis
    const dates = hospitalSeries[0].series.map(d => d.date)

    // Color palette for lines
    const colors = ['#5470c6', '#91cc75', '#fac858', '#ee6666', '#73c0de', '#3ba272', '#fc8452', '#9a60b4']

    // Build series data
    const seriesList = hospitalSeries.map((hs, idx) => ({
      name: hs.hospital_name,
      type: 'line',
      data: hs.series.map(d => d.occupancy_rate),
      smooth: true,
      symbol: 'circle',
      symbolSize: 4,
      lineStyle: { width: 2 },
      itemStyle: { color: colors[idx % colors.length] }
    }))

    const option = {
      tooltip: {
        trigger: 'axis',
        formatter: (params) => {
          if (!params || params.length === 0) return ''
          const dateIdx = params[0].dataIndex
          const dateStr = dates[dateIdx] || ''
          let html = `<div style="font-weight:600;margin-bottom:4px">${dateStr}</div>`
          params.forEach(p => {
            const hs = hospitalSeries[p.seriesIndex]
            const totalBeds = hs.series[dateIdx]?.total_beds ?? '—'
            const availableBeds = hs.series[dateIdx]?.available_beds ?? '—'
            html += `<div style="display:flex;align-items:center;gap:4px;margin:2px 0">
              <span style="display:inline-block;width:8px;height:8px;border-radius:50%;background:${p.color}"></span>
              <span>${p.seriesName}</span>
              <span style="margin-left:8px;font-weight:600">${p.value}%</span>
              <span style="color:#999;margin-left:4px">总床:${typeof totalBeds === 'number' ? totalBeds.toLocaleString() : totalBeds} 空床:${typeof availableBeds === 'number' ? availableBeds.toLocaleString() : availableBeds}</span>
            </div>`
          })
          return html
        }
      },
      legend: {
        data: hospitalSeries.map(hs => hs.hospital_name),
        bottom: 0
      },
      grid: {
        left: 60,
        right: 20,
        top: 20,
        bottom: 40
      },
      xAxis: {
        type: 'category',
        data: dates,
        axisLabel: {
          rotate: 45,
          fontSize: 11,
          formatter: (val) => val.slice(5) // Show MM-DD only
        },
        axisLine: { lineStyle: { color: '#ccc' } }
      },
      yAxis: {
        type: 'value',
        min: (value) => Math.floor(value.min - 1),
        max: (value) => Math.ceil(value.max + 1),
        axisLabel: { formatter: '{value}%' },
        axisLine: { show: false },
        splitLine: { lineStyle: { type: 'dashed', color: '#eee' } }
      },
      series: seriesList
    }

    chart.setOption(option)
    const resize = () => chart.resize()
    window.addEventListener('resize', resize)
    return () => {
      window.removeEventListener('resize', resize)
      chart.dispose()
    }
  }, [hospitalSeries])

  if (hospitalSeries.length === 0) {
    return <div style={{ height: 360, display: 'flex', alignItems: 'center', justifyContent: 'center', color: '#999' }}>暂无医院趋势数据</div>
  }

  return <div ref={ref} style={{ height: 360, width: '100%' }} />
}