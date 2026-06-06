一、原始需求

行业背景与问题描述：
香港多家医院需要对病床使用情况进行可视化与分析，以便医院管理层与调度人员实时了解各院区、各科室的床位占用率、空床数与历史趋势，从而优化病床分配、缩短候诊/住院等待时间并支持应急响应。现有数据以导出表（Excel/CSV）或院内床位管理系统为主，缺乏统一的前端展示与可复用 API。

预期目标：
- 构建一个端到端 demo：将原始 Excel（hospital_bed_usage_data.xlsx）处理为前端可用的数据包（demo/data_package.json）；提供简单后端 API（FastAPI）供前端与导出使用；提供静态前端展示（ECharts）。
- 支持近实时监控（near‑real‑time polling，默认轮询间隔可配置）。
- 提供可导出的 CSV，和基础的访问控制（管理员导出受限）。

所需数据与数据源：
- 原始病床表（beds）：bed_id、hospital、department、floor、room、bed_no
- 占用/事件流（occupancy_events）：bed_id、admit_time、projected_discharge_time、status（occupied/free/blocked）、patient_type
- 可选元数据：房间平面/坐标、科室映射表、床位标签

数据源举例：
- 根目录文件：hospital_bed_usage_data.xlsx（本次 Demo 的原始数据）
- 生产环境可接入：医院床位管理系统导出、HL7/ADT 消息队列或内部 API、CSV 导出

二、细化需求（已在设计与计划阶段确认）

数据处理与 ETL：
- 支持两条 ETL 路径：pandas-based（开发友好）与 pandas‑free fallback（openpyxl + SQLite / 纯 SQLite 聚合）。
- 标准化输出：生成 demo/data_package.json，包含 beds、metrics_daily（或 metrics_hourly 可选）与 meta（generated_at、raw_rows、total_beds、metrics_last_timestamp、db_path）。
- 聚合规则：对每张病床以最新事件为当前状态（latest event per bed），按科室/院区汇总 total_beds、occupied_beds、free_beds、occupancy_rate（占用率 = occupied/total）。
- 校验：提供 scripts/sample_checks_sql.py 验证原始事件行数与聚合值一致性。

后端 API（FastAPI skeleton）：
- /api/package — 返回 demo/data_package.json（供前端或外部使用）。
- /api/beds — 分页查询床位列表，支持 hospital/department/floor/status 过滤，返回每床当前状态（基于最新事件）。
- /api/metrics — 按 department 或 hospital 查询时间序列（基于 metrics_daily 优先），支持 start/end、分页。
- /api/export — 流式导出 CSV（按条件过滤），导出权限仅限 admin（需要 Authorization: Bearer <token>）。
- /api/import — 上传 Excel，触发 ETL（尝试 pandas 路径，失败则回退到 openpyxl/sqlite 路径）。
- /auth/token — 简易演示级认证接口（返回 HMAC‑签名的 token，payload 包含 role 字段）。

前端（静态 ECharts demo）：
- 主图表：按科室/院区显示占用与床位总数（柱状图）。
- 侧栏：科室列表摘要、床位表格样本（前 50 条）、Meta 信息区域（generated_at、raw_rows、total_beds、metrics_last_timestamp）。
- 部署：静态目录通过 py -3 -m http.server 或通过 Docker Compose 提供服务。

运维与验证：
- 提供 Docker Compose demo（backend 服务 + SQLite 文件挂载）以便一键启动。文件：docker-compose.demo.yml。
- CI：GitHub Actions workflow (.github/workflows/ci.yml) 在 main 分支上运行 sample checks（生成 demo 包并执行脚本）。
- 手工测试计划：docs/manual_test_plan.md 包含 ETL、前端渲染、样本校验与 auth/export 测试用例。

安全与权限：
- Demo 中实现简易 HMAC‑based token 作为示例；生产建议接入 OAuth/SSO 或公司统一身份（JWT with RS256）并把导出/管理接口限制为 admin role。

验收标准（Acceptance Criteria）：
- ETL（sqlite 路径或 pandas 路径）能成功生成 demo/data_package.json。
- frontend/index.html 能在静态服务器下加载并展示主图与 meta 区域。
- scripts/sample_checks_sql.py 输出合理的原始行数与聚合总和（Raw occupancy rows、Aggregated occupied_beds sum）。

剩余/未来工作（简要）：
- 在生产环境补全认证（SSO）、更严格的权限与审计日志。
- 增加 floor/bed 平面坐标支持与 SVG 映射（若数据可用）。
- 完善 CI：加入 lint、单元测试与集成测试；将示例的 CI checks 转为必须通过的保护检查。
- 可选：将 SQLite 替换为 Postgres，并在 Docker Compose 中加入可选 Postgres 服务。

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>
