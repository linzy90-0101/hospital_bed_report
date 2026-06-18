# UI 设计交付文档 (UI Design Deliver)

> 本文档为 UI 设计交付的索引文件，详细内容已按 `docs/ui-design-delivery-template.md` 模板拆分至以下子文档：

---

## 📂 交付文件索引

| 文件 | 说明 |
|------|------|
| [`design-tokens.json`](./design-tokens.json) | 设计令牌：颜色、字体、间距、圆角、布局常量 |
| [`page-layouts.md`](./page-layouts.md) | 页面布局：今日汇总页 + 历史信息页的线框图与布局规范 |
| [`component-specs.md`](./component-specs.md) | 组件规格：Header、Sidebar、FilterBar、SummaryCards、图表、表格等 |
| [`chart-theme.json`](./chart-theme.json) | 图表主题：ECharts 主题配置、阈值颜色映射 |
| [`backend-data-tasks.md`](./backend-data-tasks.md) | 后端数据任务：待后端提供的 API 与字段清单 |

---

## 📋 页面结构概览

### 今日汇总页
```
AppLayout
├── Header (100%, 72px)
├── Sidebar (240px) — 今日概况统计
└── MainContent
    ├── FilterBar (区域/医院/科室/查询/重置)
    ├── SummaryCards (4列: 香港整体/香港岛/九龙/新界)
    ├── ChartRow (HospitalUsageBarChart 70% + RegionUsageDonutChart 30%)
    └── CrossTable (科室 × 医院可用病房数)
```

### 历史信息页
```
AppLayout
├── Header (100%, 72px)
├── Sidebar (240px) — 历史概况统计 (⚠️ 待后端数据)
└── MainContent
    ├── FilterBar (区域/医院/科室/时间区间/查询/重置)
    ├── TopRow (DrillDownChart 35% + RegionTrendChart 65%)
    ├── HospitalTrendChart
    └── DepartmentTable
```

---

## ⚠️ 后端数据缺失项

详见 [`backend-data-tasks.md`](./backend-data-tasks.md)，主要缺失：
1. MTD 历史概况统计（平均/最高/最低使用率、平均可用病房数）
2. SummaryCards 同比变化数据
3. 趋势图悬浮详情（total_beds / available_beds）
4. DrillDownChart 下钻层级数据