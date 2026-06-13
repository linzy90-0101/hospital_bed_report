---
title: Frontend delivery: standalone HTML demo (spec patch)
date: 2026-06-12
change: hospital-bed-report
---

目的

- 在受限网络或仅需快速演示的场景下，提供一个可直接在浏览器中打开的静态演示文件（standalone HTML + ECharts CDN + tokens.json），作为 React/Web 部署的备选交付物。

变更背景

- 原 OpenSpec 假定前端交付为 React + ECharts 的可部署 Web 应用。由于目标环境可能受网络/代理限制，需在不依赖本地开发服务器或私有 npm 安装的情形下仍能演示重要可视化能力（Today 页面概览、卡片与柱状图）。

规范变更（Acceptance-affecting）

1) 可交付物（可选路径）：
   - A) 标准交付：React + ECharts 前端应用（Vite 构建产物），为默认交付方式。
   - B) 备选交付：Standalone HTML demo（today-standalone.html） + themes.json（tokens）+ README，满足离线/受限网络演示要求。该备选交付被视为等效的可交付 demo（非完全产品化替代）。

2) Standalone 要求：
   - 文件：包含 today-standalone.html（基于 ECharts CDN 的单文件演示）、themes.json（与 React 版本共享或兼容的 tokens 格式）、README（说明如何替换数据与定制 tokens）
   - 功能：能展示香港总体与子区域的使用率汇总卡片、按医院的使用率柱状图（tooltip 显示总病房数与可用病房数）、region 选择控件（可筛选/模拟过滤）
   - 数据：文件内可内置 mock 数据，也应说明如何通过本地 JSON 文件替换数据以演示真实数据（不要求自动从网络拉取）
   - 样式：使用 tokens.json 中的 CSS 变量驱动颜色/排版，替换 tokens 能即时影响外观

3) 验收标准（Acceptance Criteria）
   - 在完全离线环境下，用浏览器直接打开 today-standalone.html 能展示卡片与柱状图（无需运行本地服务器）
   - themes.json 包含必要的 token（color/typography/spacing/radii/elevation），并在 README 说明如何修改与生效流程
   - tooltip 显示字段包括：总病房数（totalBeds）、可用病房数（freeBeds）、采集时间（snapshotTime/ISO）、数据状态（sample/mock/real）

兼容性与迁移说明

- React 源码（frontend/src）与构建配置保留为主开发线，Standalone demo 仅作快速演示与离线交付。如决定弃用 React 源码，须在变更日志中标注并归档源码。
- 如未来要求将 Standalone 转为自包含可分发包（EXE），应在另行提案中列出实现方式（Electron / pkg / nexe）与安全注意事项。

示例文件清单（已添加）

- frontend/today-standalone.html
- frontend/src/themes.json  (或复制到 frontend/themes.json)
- frontend/README.md （建议添加或更新，说明 demo 使用与数据替换）

备注

- 本 Spec 补丁不改变后端 API 合同或数据 schema，且不影响 MTD/Today 的业务需求定义；仅补充前端可交付物的交付选项与验收准则，以适应演示/离线场景。
