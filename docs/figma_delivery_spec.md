Figma Delivery Specification

> ⚠️ 本文档已与 `frontend/UI design/` 下的拆分文档对齐。详细设计令牌、布局、组件规格请参考对应文件。

1) Page Layout (Frames)
- Desktop: Header (100%, 72px) + Sidebar (240px) + MainContent. 详见 [`page-layouts.md`](../frontend/UI%20design/page-layouts.md)
- 今日汇总页: FilterBar → SummaryCards(4列) → ChartRow(70%/30%) → CrossTable
- 历史信息页: FilterBar(含时间区间) → TopRow(35%/65%) → HospitalTrendChart → DepartmentTable
- Tablet / Mobile: single-column stack; Sidebar becomes collapsible panel or bottom drawer.
- Frames: Today Summary, MTD/History (each with Desktop/Tablet/Mobile variants).

2) Color Palette (Tokens)
- color.primary: #2563EB (updated from #0B66FF)
- color.primary-600: #1D4ED8
- color.surface: #FFFFFF
- color.page-bg: #F6F8FA
- color.text.primary: #111827
- color.text.muted: #6B7280
- color.success: #10B981 (updated from #16A34A)
- color.warning: #F59E0B
- color.danger: #EF4444
- Region colors:
  - color.region-1 (香港岛): #10B981 / #059669
  - color.region-2 (九龙): #FB923C / #F97316
  - color.region-3 (新界): #6366F1 / #4F46E5
- Card gradients:
  - card-hk: #2563EB → #1D4ED8
  - card-gangdao: #10B981 → #059669
  - card-jiulong: #FB923C → #F97316
  - card-xinjie: #6366F1 → #4F46E5
- Chart palette: #2563EB, #10B981, #FB923C, #6366F1, #F59E0B, #EF4444
- 详见 [`design-tokens.json`](../frontend/UI%20design/design-tokens.json)

3) Typography & Spacing (Tokens)
- Font family: Inter (with Noto Sans SC fallback)
- Sizes: h1:28px, h2:20px, h3:16px, body:14px, caption:12px
- Spacing scale: xs=4px, sm=8px, md=16px, lg=24px, xl=32px
- Radii: sm=4px, md=8px, lg=12px
- Layout: sidebarWidth=240px, headerHeight=72px
- Grid: 12-column layout for desktop, 8px spacing system

4) Component Library
- Header (页面标题 + 刷新按钮 + 通知中心 + 用户菜单, 72px)
- Sidebar (240px, 平台Logo + 导航 + 概况统计)
- FilterBar (区域/医院/科室联动下拉 + 查询/重置按钮; 历史页增加时间区间)
- SummaryCards (4列等宽, 渐变背景, 使用率环图 + 统计数据 + 同比变化)
- HospitalUsageBarChart (横向柱状图, 70%宽度, 使用率阈值着色)
- RegionUsageDonutChart (环形图, 30%宽度, 3子区域)
- CrossTable (科室×医院, 可用病房数, 零值弱化)
- DrillDownChart (可下钻柱状图, 35%宽度, 区域→医院)
- RegionTrendChart (多折线趋势图, 65%宽度)
- HospitalTrendChart (多折线趋势图, 100%宽度)
- DepartmentTable (分页排序, 使用率着色)
- 详见 [`component-specs.md`](../frontend/UI%20design/component-specs.md)

5) Responsive Breakpoints
- Mobile: <=600px (Sidebar 隐藏, 单列布局)
- Tablet: 601–899px (Sidebar 折叠为图标, 卡片2列)
- Desktop: >=900px (完整布局, 卡片4列)

6) Export Tokens & Deliverables
- ✅ `frontend/UI design/design-tokens.json` — 设计令牌
- ✅ `frontend/UI design/chart-theme.json` — ECharts 主题配置
- ✅ `frontend/UI design/page-layouts.md` — 页面布局规范
- ✅ `frontend/UI design/component-specs.md` — 组件规格说明
- ✅ `frontend/UI design/backend-data-tasks.md` — 后端数据任务
- ⏳ CSS variables (css-vars.css) — 待生成
- ⏳ Icons (icons/*.svg) — 待导出
- Naming: token.camelCase (e.g., color.primary, font.size.h2, space.3)

7) Accessibility & Guidelines
- Text contrast >= 4.5:1 for body text
- Interactive target size >= 44x44 px
- Keyboard focus states defined for interactive components

8) Figma Deliverables Checklist (to provide)
- Frames for Desktop/Tablet/Mobile with prototype flows
- Components page (all components + variants)
- Tokens page (colors, typography, spacing)
- Icons page (SVG vectors)
- Export package: design-tokens.json, css-vars.css, chart-theme.json, icons.zip

Notes
- Provide a single Figma file or a share link; label pages and components clearly. Export tokens as JSON for developer consumption.
- Design tokens and component specs are now maintained in `frontend/UI design/` directory.

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>