import React, { useEffect, useRef, useState } from 'react'
import { Card, Select, Row, Col } from 'antd'
import * as echarts from 'echarts'
import { applyTokensToDocument, buildEchartsTheme } from './lib/theme'
import tokens from './themes.json'

const { Option } = Select

export default function TodayDemo() {
  const chartRef = useRef(null)
  const [region, setRegion] = useState('all')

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
        <Col span={8}>
          <Card style={{ background: 'var(--color-surface)', color: 'var(--color-text)' }}>
            <div style={{ fontSize: 12, color: 'var(--color-text-muted)' }}>Hong Kong</div>
            <div style={{ fontSize: 24, fontWeight: 700 }}>使用率 78%</div>
            <div style={{ fontSize: 12, marginTop: 6 }}>总病房: 8,432 • 空床: 1,854</div>
          </Card>
        </Col>
        <Col span={8}>
          <Card style={{ background: 'var(--color-surface)', color: 'var(--color-text)' }}>
            <div style={{ fontSize: 12, color: 'var(--color-text-muted)' }}>Region A</div>
            <div style={{ fontSize: 24, fontWeight: 700, color: 'var(--color-primary)' }}>使用率 82%</div>
            <div style={{ fontSize: 12, marginTop: 6 }}>总病房: 2,432 • 空床: 432</div>
          </Card>
        </Col>
        <Col span={8}>
          <Card style={{ background: 'var(--color-surface)', color: 'var(--color-text)' }}>
            <div style={{ fontSize: 12, color: 'var(--color-text-muted)' }}>Region B</div>
            <div style={{ fontSize: 24, fontWeight: 700 }}>使用率 75%</div>
            <div style={{ fontSize: 12, marginTop: 6 }}>总病房: 3,400 • 空床: 850</div>
          </Card>
        </Col>
      </Row>

      <Card style={{ background: 'var(--color-surface)', color: 'var(--color-text)' }}>
        <div style={{ marginBottom: 8, fontWeight: 600 }}>Hospitals — 使用率柱状图</div>
        <div ref={chartRef} style={{ height: 320, width: '100%' }} />
      </Card>
    </div>
  )
}
