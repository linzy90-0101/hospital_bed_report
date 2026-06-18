# 后端数据任务清单 (Backend Data Tasks)

> 从 `UI_design_deliver.md` 拆分，记录前端设计所需但后端尚未提供的数据接口。

---

## ⚠️ 待后端提供的数据接口

### 1. MTD 历史概况统计 (Sidebar)

| 字段 | 说明 | 示例值 | 优先级 |
|------|------|--------|--------|
| avg_occupancy_rate | 最近7天平均使用率 | 81% | 高 |
| max_occupancy_rate | 最近7天最高使用率 | 87% | 高 |
| min_occupancy_rate | 最近7天最低使用率 | 74% | 高 |
| avg_available_beds | 最近7天平均可用病房数 | 972 | 高 |
| last_update_time | 数据更新时间 | 每日20:00 | 中 |

**建议API**: `GET /api/mtd/summary-stats?days=7`

---

### 2. 同比变化数据 (SummaryCards)

| 字段 | 说明 | 示例值 | 优先级 |
|------|------|--------|--------|
| yoy_change | 与去年同期使用率变化百分比 | +2.3% / -1.5% | 中 |

**说明**: SummaryCards 中"同比变化"字段需要去年同期数据。前端预留显示位置，数据缺失时显示 "--"。

**建议API**: 在 `GET /api/today/summary` 响应中增加 `yoy_change` 字段

---

### 3. 趋势图悬浮详情 (RegionTrendChart / HospitalTrendChart)

| 字段 | 说明 | 优先级 |
|------|------|--------|
| total_beds | 每日快照的总病房数 | 高 |
| available_beds | 每日快照的可用病房数 | 高 |

**说明**: 当前 MTD 趋势数据仅包含 `occupancy_rate`，悬浮提示需要同时显示总病房数和可用病房数。

**建议API**: 在 `GET /api/mtd/series` 的每条记录中增加 `total_beds` 和 `available_beds` 字段

---

### 4. 下钻数据 (DrillDownChart)

| 字段 | 说明 | 优先级 |
|------|------|--------|
| 区域→医院层级数据 | 点击区域后展示该区域下各医院使用率 | 高 |

**说明**: DrillDownChart 需要从区域级别下钻到医院级别，需要后端支持层级查询。

**建议API**: `GET /api/mtd/drilldown?level=region` 和 `GET /api/mtd/drilldown?level=hospital&region_id=xxx`

---

## 已有数据接口 (参考)

| 接口 | 数据文件 | 状态 |
|------|----------|------|
| 今日汇总 | `demo/today.json` | ✅ 已有 |
| MTD趋势 | `demo/mtd_summary.json` | ⚠️ 需补充 total_beds/available_beds |
| 科室表格 | `demo/departments_table.json` | ✅ 已有 |

---

## 前端兼容策略

1. **数据缺失时**: 显示 "--" 或 "数据加载中"，不阻塞页面渲染
2. **API未就绪时**: 使用 `demo/` 目录下的 JSON 文件作为 fallback
3. **渐进增强**: 后端接口就绪后，前端仅需修改数据获取层，无需改动组件结构