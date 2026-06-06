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

注：该文档为中文翻译稿，若需将 openspec 中的 design.md 覆盖为中文或生成手动的 handoff 包并运行 guard，告诉我是否继续执行。

决策（已确认）

- 实时性：采用近实时（轮询）策略，默认前端轮询间隔设为 60 秒（可配置为 30s / 60s / 5m）。该方案实现简单、部署成本低，适合 demo 与管理看板；若未来需秒级更新，可迁移到事件驱动（WebSocket + 消息队列）。
- 床位平面图数据：当前无床位坐标/房间 SVG 映射，采用按 room/floor/ward 聚合的分布视图（矩形网格或列表）。将来若提供坐标/SVG，建议字段格式：{bed_id, room, floor, x, y, svg_template}。
- API 合约：采用 page+limit 分页（demo），导出采用服务端流式 CSV（Content-Disposition），CSV 字段建议：bed_id,hospital,department,floor,room,bed_no,status,admit_time,projected_discharge_time。前端与后端均应支持可配置的轮询间隔（默认 60s）。
