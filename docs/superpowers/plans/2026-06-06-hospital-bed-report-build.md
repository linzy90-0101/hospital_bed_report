---
change: hospital-bed-report
design-doc: docs/superpowers/specs/2026-06-04-hospital-bed-report-design.md
base-ref: null  # Repo not a git repository; set to null
---

Build Plan: 将根目录的 hospital_bed_usage_data.xlsx 处理成前端 API 所需的数据格式/数据包（demo 交付）

目标
- 提供可被前端直接消费的 API：/api/metrics（按区域/医院/科室/时间聚合）、/api/beds（床位清单/空闲列表）、/api/export（按筛选导出CSV/JSON 包）。
- 输出一套 demo 数据包（JSON 或压缩包），支持离线演示。

任务分解

1. ETL 设计与实现（已部分完成）
   - 确认字段映射与缺失值处理规则（完成：import_data.py）。
   - 增加时间字段解析、标准化时区与时间格式处理。
   - 输出聚合表：按 hour/day/department/hospital/region 预计算统计并写入聚合表（e.g., metrics_hourly, metrics_daily）。
   - 验收：运行导入脚本后，聚合表存在且数据与 Excel 源一致（抽样校验）。

2. 后端 API 完善
   - /api/metrics: 支持 group_by、start/end、pagination/limit 参数，返回时间序列与聚合值。
   - /api/beds: 支持多维筛选，返回床位详情与当前状态。
   - /api/export: 支持流式导出 CSV（避免 OOM），并支持按筛选导出 JSON 包。
   - 验收：前端示例页面能调用并正确渲染数据。

3. Demo 数据包与导出
   - 生成 demo JSON 包（包含 beds、metrics 示例），或压缩包（zip）。
   - 提供脚本生成 demo 包：scripts/gen_demo_package.py
   - 验收：可以离线将 demo 包加载到前端并完成演示流程。

4. 前端适配（stub）
   - 提供轻量前端 stub 或数据契约文档，说明 API 请求/返回示例。
   - 验收：使用静态页面读取 demo JSON 包并渲染基本图表。

5. 测试与 CI（可选）
   - 单元测试 ETL 核心函数，集成测试 API 返回示例数据。

部署与演示
- 使用 docker-compose.demo.yml 运行后端（SQLite demo.db）并提供导入脚本导入 hospital_bed_usage_data.xlsx。
- 提供 README 中的一键演示步骤。

风险与注意
- 若需近实时更新，需设计轮询或变更流（此计划以批量导入/定时刷新为主）。
- 床位平面图依赖额外元数据；若缺失，将退化为列表视图或基于房间聚合的简化分布图。

时间与交付顺序（建议）
- 第 1 周：完善 ETL（时间解析、聚合表），完成 API 基础端点
- 第 2 周：demo 包、前端 stub、导出功能与验收


