import React, { useEffect, useRef, useState } from 'react'
import { Card, Select, Row, Col } from 'antd'
import * as echarts from 'echarts'
import { applyTokensToDocument, buildEchartsTheme } from './lib/theme'
import tokens from './themes.json'

const { Option } = Select

export default function TodayDemo() {
  const chartRef = useRef(null)
  const [region, setRegion] = useState('all')

  // Mock summary data matching the API structure
  const summary = {
    region: { region_id: 'hk', region_name: '香港', total_beds: 119546, available_beds: 3408, occupied_beds: 116138, occupancy_rate: 97.15 },
    subregions: [
      { subregion_id: 'sr_jiulong', subregion_name: '九龙', total_beds: 39634, available_beds: 1030, occupied_beds: 38604, occupancy_rate: 97.4 },
      { subregion_id: 'sr_xinjie', subregion_name: '新界', total_beds: 39630, available_beds: 1404, occupied_beds: 38226, occupancy_rate: 96.46 },
      { subregion_id: 'sr_gangdao', subregion_name: '港岛', total_beds: 40282, available_beds: 974, occupied_beds: 39308, occupancy_rate: 97.58 }
    ]
  }

  useEffect(() => {
    applyTokensToDocument(tokens)
    try {
      if (echarts && echarts.registerTheme) {
        echarts.registerTheme(tokens.meta?.name || 'hk-theme', buildEchartsTheme(tokens))
      }
    } catch (e) {
      // ignore
    }
  }, [])

  useEffect(() => {
    if (!chartRef.current) return
    const chart = echarts.init(chartRef.current, tokens.meta?.name || 'hk-theme')
    const hospitals = ['QEH', 'PMH', 'POH', 'KWH', 'AH']
    const values = [80, 70, 75, 68, 82]
    const freeBeds = [200, 120, 160, 90, 230]
    const option = {
      tooltip: {
        trigger: 'axis',
        axisPointer: { type: 'shadow' },
        formatter: params => {
          const p = params[0]
          const idx = p.dataIndex
          return `${p.name}<br/>使用率: ${p.value}%<br/>总床: ${Math.round(values[idx] / 100 * (values[idx] + freeBeds[idx]))} • 空床: ${freeBeds[idx]}`
        }
      },
      xAxis: {
        type: 'category',
        data: hospitals,
        axisLine: { lineStyle: { color: 'var(--color-text-muted)' } },
        axisLabel: { color: 'var(--color-text)' }
      },
      yAxis: {
        type: 'value',
        axisLine: { show: false },
        axisLabel: { formatter: '{value} %', color: 'var(--color-text)' }
      },
      series: [
        {
          name: '使用率',
          type: 'bar',
          data: values,
          itemStyle: { color: 'var(--color-primary)' },
          barWidth: '48%'
        }
      ]
    }
    chart.setOption(option)
    const resize = () => chart.resize()
    window.addEventListener('resize', resize)
    return () => {
      window.removeEventListener('resize', resize)
      chart.dispose()
    }
  }, [region])

  return (
    <div style={{ background: 'var(--color-bg)', minHeight: '100vh', padding: 24, fontFamily: "var(--typography-fontFamily)" }}>
      <Row justify="space-between" align="middle" style={{ marginBottom: 12 }}>
        <Col>
          <h1 style={{ color: 'var(--color-text)', fontSize: 'var(--typography-h1, 20px)', margin: 0 }}>Today — Hospital Bed Overview (20:00 snapshot)</h1>
        </Col>
        <Col>
          <Select value={region} onChange={setRegion} style={{ width: 200 }}>
            <Option value="all">All Regions</Option>
            <Option value="region-1">Region A</Option>
            <Option value="region-2">Region B</Option>
            <Option value="region-3">Region C</Option>
          </Select>
        </Col>
      </Row>

      <Row gutter={12} style={{ marginBottom: 16 }}>
        <Col span={6}>
          <Card style={{ background: 'var(--color-surface)', color: 'var(--color-text)' }}>
            <div style={{ fontSize: 12, color: 'var(--color-text-muted)' }}>{summary.region.region_name}</div>
            <div style={{ fontSize: 24, fontWeight: 700 }}>使用率 {summary.region.occupancy_rate}%</div>
            <div style={{ fontSize: 12, marginTop: 6 }}>总病房: {summary.region.total_beds.toLocaleString()} • 空床: {summary.region.available_beds.toLocaleString()}</div>
          </Card>
        </Col>
        {summary.subregions.map(sr => (
          <Col span={6} key={sr.subregion_id}>
            <Card style={{ background: 'var(--color-surface)', color: 'var(--color-text)' }}>
              <div style={{ fontSize: 12, color: 'var(--color-text-muted)' }}>{sr.subregion_name}</div>
              <div style={{ fontSize: 24, fontWeight: 700 }}>使用率 {sr.occupancy_rate}%</div>
              <div style={{ fontSize: 12, marginTop: 6 }}>总病房: {sr.total_beds.toLocaleString()} • 空床: {sr.available_beds.toLocaleString()}</div>
            </Card>
          </Col>
        ))}
      </Row>

      <Card style={{ background: 'var(--color-surface)', color: 'var(--color-text)' }}>
        <div style={{ marginBottom: 8, fontWeight: 600 }}>Hospitals — 使用率柱状图</div>
        <div ref={chartRef} style={{ height: 320, width: '100%' }} />
      </Card>
    </div>
  )
}