# Tasks

- [ ] 1. 数据模型与数据库搭建（schema、迁移脚本，使用 Alembic） — 验收：能够在 Postgres/SQLite 中存储样例数据
- [ ] 2. ETL 脚本（pandas 解析 hospital_bed_usage_data.xlsx，清洗、计算使用率，已部分完成 import_data.py） — 验收：可生成聚合表与空床清单
- [ ] 3. 聚合实现（backend/etl/aggregate.py）— 生成 metrics_hourly, metrics_daily，并建立索引 — 验收：聚合表数据与原始样本一致（抽样校验）
- [ ] 4. 后端 API（FastAPI）— /api/metrics, /api/beds, /api/export（流式 CSV），支持 page+limit 分页与过滤 — 验收：API 返回与聚合数据一致
- [ ] 5. 前端 Dashboard（React + ECharts）— 支持按 room/floor 聚合展示（无坐标情况下），实现轮询（默认 60s 可配）与下钻功能 — 验收：在 Demo 下能完成全部交互
- [ ] 6. 后端任务/调度（APScheduler 或 Celery 可选）— 验收：支持定期数据刷新（cron 任务或独立 worker）
- [ ] 7. 身份验证与权限（JWT，role: admin|user）— 导出仅限 admin；记录访问日志 — 验收：能区分权限并记录日志
- [ ] 8. 部署与容器化（docker-compose.demo.yml）— 验收：一键启动 demo 并导入示例数据
- [ ] 9. 测试与验证（sample_checks.py）— 验收：ETL 与聚合通过抽样测试
- [ ] 10. 文档与数据契约（docs/data_contracts.md）— 验收：包含 API 示例与 CSV 字段说明
- [ ] 11. Demo 数据包生成（scripts/gen_demo_package.py）— 验收：生成 demo/data_package.json 可供前端离线加载

Acceptance criteria

- 所有关键视图（使用率趋势、床位分布、空床清单、压力排行）可交互查询并正确导出数据。 
- 前端以轮询方式实现近实时展示（默认 60s）。
