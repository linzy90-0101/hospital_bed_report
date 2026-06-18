# UI 设计交付模板

> **用途**：从 Figma / Sketch / Adobe XD 等设计工具导出设计时，按此模板填写后提供给开发（或 AI 辅助编码），即可高效转换为界面代码。
> **原则**：Design Tokens JSON 为单一真理源；布局与组件用结构化文字描述；截图作为视觉参考。

---

## 1. Design Tokens（必需）

将以下 JSON 填写为实际值，可直接从 Figma Tokens 插件导出后粘贴：

```json
{
  "meta": {
    "name": "主题名称",
    "mode": "light | dark",
    "version": "1.0.0"
  },
  "color": {
    "primary": "",
    "primary-600": "",
    "primary-400": "",
    "primary-200": "",
    "surface": "",
    "page-bg": "",
    "text": { "primary": "", "muted": "" },
    "success": "",
    "warning": "",
    "danger": "",
    "region": { "region-1": "", "region-2": "", "region-3": "" },
    "chartPalette": []
  },
  "typography": {
    "fontFamily": "",
    "h1": "28px", "h2": "20px", "body": "14px", "caption": "12px"
  },
  "spacing": { "xs": "4px", "sm": "8px", "md": "16px", "lg": "24px", "xl": "32px" },
  "radii": { "sm": "4px", "md": "8px", "lg": "12px" },
  "elevation": {
    "level-1": "0 1px 2px rgba(0,0,0,0.2)",
    "level-2": "0 4px 8px rgba(0,0,0,0.25)"
  },
  "breakpoints": { "mobile": "600px", "tablet": "900px", "desktop": "1200px" }
}
```

---

## 2. 页面布局（必需）

按页面逐个描述组件树与布局比例。格式：`组件名 (宽度比例, 高度/自适应)`。

### 页面：[页面名称]

```
Header (full-width, 56px)
  └ Logo | Tab切换 | 用户菜单
FilterBar (full-width, padding: space-md)
  └ 筛选项1 | 筛选项2 | 筛选项3
Main (flex row, gap: space-lg)
  ├ Left (70%)
  │   ├ SummaryCards (grid 4列)
  │   └ ChartArea (自适应高度)
  └ Right (30%)
      ├ SideCard
      └ DataTable
Footer (full-width, 40px)
```

**响应式变化**：
- Tablet (601-899px)：Main 变为单列，Right 移到 Left 下方
- Mobile (≤600px)：FilterBar 折叠为下拉，SummaryCards 变为 2 列

---

## 3. 组件规格（推荐）

每个组件的样式规则与状态：

| 组件名 | Token 引用 | 状态/变体 | 备注 |
|--------|-----------|----------|------|
| SummaryCard | padding: space-md, radius: radii.md | default / success / warning / danger | 使用率阈值变色 |
| FilterBar | gap: space-sm | collapsed / expanded | Mobile 下折叠 |
| BarChart | chartPalette, radius: radii.sm | loading / empty / normal | tooltip 显示详情 |
| DataTable | font: caption, stripe: page-bg | sorted / paginated | 虚拟滚动 |

---

## 4. 图表主题（如适用）

```json
{
  "backgroundColor": "引用 color.surface",
  "textStyle": { "color": "引用 color.text.primary", "fontFamily": "引用 typography.fontFamily" },
  "color": "引用 color.chartPalette",
  "categoryAxis": { "axisLine": {}, "axisLabel": {} },
  "valueAxis": { "splitLine": {}, "axisLabel": {} },
  "tooltip": { "backgroundColor": "", "textStyle": {} }
}
```

---

## 5. 截图参考（必需）

| 断点 | 文件名 | 说明 |
|------|--------|------|
| Desktop (≥1200px) | `screenshots/page-desktop.png` | 完整布局 |
| Tablet (601-899px) | `screenshots/page-tablet.png` | 单列布局 |
| Mobile (≤600px) | `screenshots/page-mobile.png` | 折叠布局 |

---

## 6. 图标与资源（推荐）

- 图标目录：`icons/`，格式 SVG，命名语义化（如 `icon-filter.svg`）
- 图片资源：`assets/`，格式 PNG/WebP

---

## 7. 变更记录

| 日期 | 版本 | 变更内容 |
|------|------|---------|
| | 1.0.0 | 初始设计 |

---

## 快速检查清单

- [ ] Design Tokens JSON 已填写完整
- [ ] 每个页面的布局树已描述
- [ ] 组件规格表已填写（至少核心组件）
- [ ] Desktop / Tablet / Mobile 截图已提供
- [ ] SVG 图标已导出
- [ ] 颜色对比度符合 WCAG AA（正文 ≥ 4.5:1）
- [ ] 交互目标尺寸 ≥ 44×44px