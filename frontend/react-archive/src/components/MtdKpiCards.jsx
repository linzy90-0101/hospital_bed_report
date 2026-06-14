import React, { useState } from 'react'
import { Row, Col, Card } from 'antd'

/**
 * MTD KPI Cards with drill-down support.
 * Shows Hong Kong region + 3 subregions by default.
 * Clicking a subregion drills down to show its hospitals.
 * Clicking the region card or breadcrumb returns to top level.
 *
 * Props:
 *   byRegion: array from mtd/summary response's by_region field
 *   onDrillDown: optional callback(drillLevel, drillId) when drill level changes
 */
export default function MtdKpiCards({ byRegion = [], onDrillDown }) {
  const [drillLevel, setDrillLevel] = useState('region') // 'region' | 'subregion'
  const [drillSubregion, setDrillSubregion] = useState(null)

  // Get the top-level region (Hong Kong)
  const region = byRegion[0] || {}
  const subregions = region.subregions || []

  // Handle drill-down click on a subregion card
  const handleSubregionClick = (sr) => {
    setDrillLevel('subregion')
    setDrillSubregion(sr)
    if (onDrillDown) onDrillDown('subregion', sr.subregion_id)
  }

  // Handle clicking back to region level
  const handleBackToRegion = () => {
    setDrillLevel('region')
    setDrillSubregion(null)
    if (onDrillDown) onDrillDown('region', null)
  }

  // Render a KPI card
  const renderCard = (name, rate, totalBeds, availableBeds, onClick, clickable) => (
    <Card
      hoverable={!!onClick}
      onClick={onClick || undefined}
      style={clickable ? { cursor: 'pointer', transition: 'box-shadow 0.2s' } : {}}
    >
      <div style={{ fontSize: 12, color: '#666' }}>{name}</div>
      <div style={{ fontSize: 20, fontWeight: 700 }}>
        {rate !== undefined && rate !== null ? `${rate}%` : 'N/A'}
      </div>
      <div style={{ fontSize: 12, marginTop: 4 }}>
        总病房: {totalBeds !== undefined ? totalBeds.toLocaleString() : '—'} • 空床: {availableBeds !== undefined ? availableBeds.toLocaleString() : '—'}
      </div>
    </Card>
  )

  // Region level: show region + subregions
  if (drillLevel === 'region' || !drillSubregion) {
    return (
      <div>
        <Row gutter={12} style={{ marginTop: 12 }}>
          <Col span={6}>
            {renderCard(
              region.region_name || '香港',
              region.occupancy_rate,
              region.total_beds,
              region.available_beds,
              null,
              false
            )}
          </Col>
          {subregions.map((sr) => (
            <Col span={6} key={sr.subregion_id || sr.subregion_name}>
              {renderCard(
                sr.subregion_name,
                sr.occupancy_rate,
                sr.total_beds,
                sr.available_beds,
                () => handleSubregionClick(sr),
                true
              )}
            </Col>
          ))}
        </Row>
        <div style={{ marginTop: 8, fontSize: 12, color: '#999' }}>
          💡 点击子区域卡片可向下钻取至医院级别
        </div>
      </div>
    )
  }

  // Subregion drill-down: show subregion + its hospitals
  const hospitals = drillSubregion.hospitals || []
  return (
    <div>
      <Row gutter={12} style={{ marginTop: 12 }}>
        <Col span={6}>
          {renderCard(
            drillSubregion.subregion_name,
            drillSubregion.occupancy_rate,
            drillSubregion.total_beds,
            drillSubregion.available_beds,
            handleBackToRegion,
            true
          )}
        </Col>
        {hospitals.map((h) => (
          <Col span={6} key={h.hospital_id || h.hospital_name}>
            {renderCard(
              h.hospital_name,
              h.occupancy_rate,
              h.total_beds,
              h.available_beds,
              null,
              false
            )}
          </Col>
        ))}
      </Row>
      <div style={{ marginTop: 8, fontSize: 12, color: '#999' }}>
        <a onClick={handleBackToRegion} style={{ cursor: 'pointer' }}>← 返回区域概览</a>
        &nbsp;|&nbsp; 当前: {drillSubregion.subregion_name} → 医院级别
      </div>
    </div>
  )
}