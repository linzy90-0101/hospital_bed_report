# Comet Design Handoff

- Change: hospital-bed-report
- Phase: design
- Mode: compact
- Context hash: 4bc281d3bec54c5c3aa422531ce1e1ec85235df24f806a3b6c2cdec7785189f4

Generated-by: comet-handoff.sh

OpenSpec remains the canonical capability spec. This handoff is a deterministic, source-traceable context pack, not an agent-authored summary.

## openspec/changes/hospital-bed-report/proposal.md

- Source: openspec/changes/hospital-bed-report/proposal.md
- Lines: 1-22
- SHA256: b9e8e8d40b5cb13b8d5dd6fca3c6848e1d29a15a4e5da57f8dbcdd4eb8edb0df

```md
Problem

根据 requirement.md，需要构建一个用于实时监控香港医院病床使用情况的可视化大屏，支持按区域/医院/科室/时间筛选、下钻、导出数据，并展示使用率、空床清单、分布图与床位压力排行。

Goals

- 提供实时/近实时的床位使用率统计与可视化
- 支持按区域/医院/科室/时间窗口筛选与下钻
- 可导出选定时间段的床位清单与统计数据
- 提供交互式大屏（图表、地图、列表）供管理人员使用

Scope

- 输入数据：hospital_bed_usage_data.xlsx（可扩展为持续数据源）
- 产出：后端 API (FastAPI) + 前端可视化大屏 (React + ECharts) + 数据处理脚本 (pandas)

Non-goals

- 不包含电子病历深度集成或实时床位物理传感器接入（可作为后续扩展）

Assumptions

- 原始数据结构包含：科室名称、总病床数、占用病床数、空闲病床数、病人类型、入院/预计出院时间、楼层/房间/床位编号。```

## openspec/changes/hospital-bed-report/design.md

- Source: openspec/changes/hospital-bed-report/design.md
- Lines: 1-49
- SHA256: 924054b4a10a3ce743a59e1013dd30a2fd322aa67f55072b1131355857d5d3b1

```md
---
comet_change: hospital-bed-report
role: technical-design
canonical_spec: openspec
---

高层设计（已选择 Python 后端）

1）数据导入与 ETL
- 使用 Python（pandas）从 hospital_bed_usage_data.xlsx 进行初始导入。提供一个清洗与规范化字段的导入脚本，计算占用率指标并写入数据库。
- 支持通过定时任务（cron / Windows 任务计划）或后台工作者（Celery）定期刷新数据。

2）存储
- 生产环境建议使用 PostgreSQL；演示/原型可使用 SQLite。
- 模式示例：hospitals（医院）、departments（科室）、wards（病区）、beds（床位）、occupancy_events（占用事件：patient_id、admit_time、projected_discharge_time、bed_id、status）。
- 使用 Alembic 管理数据库迁移。

3）后端 API
- 使用 FastAPI（Python）配合 SQLAlchemy 或 SQLModel（异步或同步实现均可）作为 ORM。
- 提供聚合指标、床位清单、筛选、CSV 导出与数据导入等端点。
- 使用 pydantic 定义数据模型与验证，保证 API 合约清晰。

4）ETL 与数据处理
- 使用 pandas 解析 Excel 并做聚合计算；实现健壮的数据校验与缺失值处理策略。
- 对常用聚合（按小时/天）进行预计算，并在需要时使用缓存（例如 Redis）以提升查询性能。

5）前端
- 使用 React + ECharts 实现图表展示；使用 Ant Design 提供 UI 组件。仪表盘应支持筛选、下钻与导出 CSV 功能。

6）认证与访问控制
- 初始版本采用轻量级 JWT 认证；设计时预留与医院 SSO 集成的扩展点。

7）部署
- 为后端与前端分别构建 Docker 镜像，并用 Docker Compose 支持本地/演示环境部署。生产环境建议使用云托管的 Postgres 与容器编排平台（如 Kubernetes）。

示例 API
- GET /api/metrics?group_by=region|hospital|department&start=...&end=...
- GET /api/beds?region=&hospital=&department=&status=free|occupied
- POST /api/import （multipart/form-data 上传 Excel）

依赖库建议
- 后端：fastapi、uvicorn、sqlalchemy 或 sqlmodel、alembic、pandas、pydantic、psycopg2-binary、aiofiles
- 前端：react、echarts、antd、axios

验收标准
- 仪表盘展示的占用率与 Excel 源数据一致
- 筛选与下钻返回一致且正确的结果
- 导出的 CSV 与当前筛选视图匹配

注：该文档为中文翻译稿，若需将 openspec 中的 design.md 覆盖为中文或生成手动的 handoff 包并运行 guard，告诉我是否继续执行。```

## openspec/changes/hospital-bed-report/tasks.md

- Source: openspec/changes/hospital-bed-report/tasks.md
- Lines: 1-16
- SHA256: e5b47d8a8adce633e662b948fc21e3e1692eb01b37bc73f40562f036e6391f52

```md
# Tasks

- [ ] 1. 数据模型与数据库搭建（schema、迁移脚本，使用 Alembic） — 验收：能够在 Postgres 中存储样例数据
- [ ] 2. ETL 脚本（pandas 解析 hospital_bed_usage_data.xlsx，清洗、计算使用率） — 验收：可生成聚合表与空床清单
- [ ] 3. 后端 API（FastAPI）— 聚合指标、床位清单、CSV 导出、数据导入接口 — 验收：API 返回与 ETL 一致的数据
- [ ] 4. 前端 Dashboard（React + ECharts）— 时间序列、分布图、表格、筛选、下钻、导出 — 验收：按需求展示所有视图并可导出
- [ ] 5. 后端任务/调度（可选 Celery 或 APScheduler）— 验收：支持定期数据刷新
- [ ] 6. 身份验证与权限（JWT，后期支持 SSO）— 验收：内部用户可登录并访问仪表盘
- [ ] 7. 部署与容器化（Docker + Docker Compose）— 验收：可在单机容器中运行服务
- [ ] 8. 测试与验证（单元/集成）— 验收：关键 API 和 ETL 有测试覆盖
- [ ] 9. 文档与使用手册 — 验收：包含部署和数据导入步骤
- [ ] 10. 性能优化（如有必要） — 验收：数据导入时间与查询性能达到目标

Acceptance criteria

- 所有关键视图（使用率趋势、床位分布、空床清单、压力排行）可交互查询并正确导出数据。
```

