import React from 'react'
import { Tabs } from 'antd'
import TodayPage from './pages/TodayPage'
import MTDPage from './pages/MTDPage'
import './index.css'

const { TabPane } = Tabs

export default function App() {
  return (
    <React.StrictMode>
      <div style={{ padding: 12 }}>
        <Tabs defaultActiveKey="today">
          <TabPane tab="Today" key="today">
            <TodayPage />
          </TabPane>
          <TabPane tab="MTD" key="mtd">
            <MTDPage />
          </TabPane>
        </Tabs>
      </div>
    </React.StrictMode>
  )
}
