# Hospital Bed Report — API 合同草案

说明：此文档为前端与后端对接的最小可用 API 合同草案，包含 Today（实时快照）与 MTD（月度汇总与趋势）所需的端点、请求参数、返回字段与示例 payload。时区默认使用香港时间（Asia/Hong_Kong，UTC+8）。

---

## 统一字段说明（类型/含义）
- `timestamp` (string, ISO 8601, e.g. `2024-12-30T20:00:00+08:00`)：数据时间戳，所有按日趋势点代表当天 20:00 的快照。
- `region_id`, `subregion_id`, `hospital_id`, `department_id` (string)：标准唯一 ID（后端应提供主数据字典）。
- `region_name`, `subregion_name`, `hospital_name`, `department_name` (string)
- `total_beds` (integer)：病房/床位总数（分母）。
- `available_beds` (integer)：当时可用空床数。
- `occupied_beds` (integer)：当时占用床数（可由 total - available 计算）。
- `occupancy_rate` (number, 0-100, percent)：占用率，建议后端按公式计算并返回： occupancy_rate = round(occupied_beds / total_beds * 100, 2)
- `note` (string, optional)：数据质量或计算说明。

---

## 1) 主数据字典（Lookup）
GET /api/v1/lookup/hierarchy
- 描述：返回区域/子区域/医院/科室的层级映射与 ID 对照。
- 请求：无
- 返回示例：
{
  "data": [
    {"region_id":"hk","region_name":"香港","subregions":[
      {"subregion_id":"sr1","subregion_name":"九龙","hospitals":[
        {"hospital_id":"hosp1","hospital_name":"九龙医院","departments":[
          {"department_id":"d1","department_name":"急诊"}
        ]}
      ]}
    ]}
  ]
}

用途：前端用于筛选器联动、展示名称、排序。

---

## 2) Today 快照（单时刻/默认取最近一天 20:00 快照）
GET /api/v1/today/snapshot
- 描述：返回指定时间点（或默认当天 20:00）各层级（region/subregion/hospital/department）的指标
- 请求参数（query）：
  - `timestamp` (optional, ISO string) — 指定快照时间；缺省则以当天 20:00 为准（若当天无 20:00 快照，则取最近早于或等于 20:00 的记录）。
  - `region_id` (optional)
  - `hospital_id` (optional)
  - `department_id` (optional)
- 返回结构：
{
  "timestamp":"2026-06-13T20:00:00+08:00",
  "summary": {
    "region": {"region_id":"hk","region_name":"香港","total_beds":3000,"available_beds":120,"occupied_beds":2880,"occupancy_rate":96.0},
    "subregions": [
      {"subregion_id":"sr1","subregion_name":"九龙","total_beds":1200,"available_beds":50,"occupied_beds":1150,"occupancy_rate":95.83}
    ]
  },
  "hospitals": [
    {"hospital_id":"hosp1","hospital_name":"九龙医院","total_beds":500,"available_beds":10,"occupied_beds":490,"occupancy_rate":98.0}
  ],
  "departments_cross_table": {
    "columns": ["hospital_id","hospital_name","dept1","dept2"],
    "rows": [
      {"department_id":"d1","department_name":"急诊","values":{"hosp1":5,"hosp2":3}}
    ]
  }
}

说明：
- `summary.region` 为顶层（香港）指标，`subregions` 列表包含下辖子区域汇总。
- `hospitals` 包含当前筛选/范围内医院的快照，每个元素均包含 total/available/occupied/occupancy_rate。
- `departments_cross_table` 为交叉表结构示例，可按需要调整为列/行翻转的格式。

---

## 3) MTD（月度汇总与趋势）
### 3.1 月度区域汇总（可下钻）
GET /api/v1/mtd/summary
- 描述：返回给定时间区间内按天汇总的趋势或按区域汇总的月度统计（默认按日趋势）。
- 请求参数（query）：
  - `start_date` (required, YYYY-MM-DD)
  - `end_date` (required, YYYY-MM-DD)
  - `region_id` (optional)
  - `hospital_id` (optional)
  - `department_id` (optional)
- 返回示例（趋势格式）：
{
  "start_date":"2026-06-01",
  "end_date":"2026-06-13",
  "unit":"daily_snapshot_20pm",
  "series": [
    {"date":"2026-06-01","region_id":"hk","total_beds":3000,"available_beds":150,"occupied_beds":2850,"occupancy_rate":95.0},
    {"date":"2026-06-02","region_id":"hk","total_beds":3000,"available_beds":140,"occupied_beds":2860,"occupancy_rate":95.33}
  ],
  "by_region": [ /* optional grouped summary for each region/subregion */ ]
}

说明：前端绘图时取 `series[].date` 与 `occupancy_rate`；tooltip 可显示 total/available。

### 3.2 医院级趋势
GET /api/v1/mtd/hospital_trends
- 请求与返回类似 `/mtd/summary`，但 `series` 中包含 `hospital_id`，可按医院分组返回多条 series 以绘制对比图。

### 3.3 科室级表格（按日）
GET /api/v1/mtd/departments_table
- 描述：返回按科室与日期的矩阵数据或行列表，用于表格展示（列为日期或可展开细节）。
- 返回示例（行式）：
{
  "columns":["department_id","department_name","2026-06-01","2026-06-02","..."],
  "rows":[
    {"department_id":"d1","department_name":"急诊","2026-06-01":5,"2026-06-02":4}
  ]
}

---

## 4) 参数与聚合规则（必须明确）
- 每日点的定义：应明确为“当天 20:00 的快照”。实现上建议：按 `timestamp` 找到最接近且不晚于当天 20:00 的记录；若无记录则返回空或使用最近可用记录并在 `note` 标注。
- 占用数计算：优先由后端返回 `total_beds`、`available_beds`，并由后端或前端计算 `occupied_beds` 与 `occupancy_rate`（建议后端计算并返回以保证一致性）。
- 聚合规则：区域/子区域/医院汇总应为字段求和（total_beds 求和，available_beds 求和），再计算占用率为合计占用 / 合计总床数。
- 缺失/异常值：当 `total_beds` 为 0 或 null，应在响应中用 `note` 标注并在前端显示为 N/A。

---

## 5) 示例 mock payload（简短）
### Today snapshot 示例
{
  "timestamp":"2026-06-13T20:00:00+08:00",
  "summary":{
    "region": {"region_id":"hk","region_name":"香港","total_beds":3000,"available_beds":120,"occupied_beds":2880,"occupancy_rate":96.0}
  },
  "hospitals":[
    {"hospital_id":"hosp1","hospital_name":"九龙医院","total_beds":500,"available_beds":10,"occupied_beds":490,"occupancy_rate":98.0},
    {"hospital_id":"hosp2","hospital_name":"港岛医院","total_beds":700,"available_beds":40,"occupied_beds":660,"occupancy_rate":94.29}
  ]
}

### MTD trend 简短示例
{
  "start_date":"2026-06-01",
  "end_date":"2026-06-07",
  "series":[
    {"date":"2026-06-01","total_beds":3000,"available_beds":150,"occupied_beds":2850,"occupancy_rate":95.0},
    {"date":"2026-06-02","total_beds":3000,"available_beds":140,"occupied_beds":2860,"occupancy_rate":95.33}
  ]
}

---

## 6) 关于原始文件 `hospital_bed_usage_data.xlsx` 的数据处理建议（是否需要你来解读/清洗）
短答：需要。

为了让前端能直接对接上述 API，后端或 ETL 需将 Excel 原始表处理为规范化时间序列与维度表。下面为详细处理步骤，供你或我实现：

1) 确认字段映射（必须）：
   - 日期/时间列 -> `timestamp`（转 ISO，按 Asia/Hong_Kong 时区）
   - Region/Subregion/Hospital/Department 名称与 ID（若 Excel 仅有名称，需要建立唯一 ID）
   - `total_beds`、`available_beds`（或等价指标）

2) 归一化：将数据展开为一条条快照记录：每行一条 `timestamp` + `hospital_id` + `department_id` + 床位指标

3) 去重/排序：对同一 hospital/department 在同一 timestamp 的重复记录取最后一条或按质量规则聚合

4) 生成每日 20:00 快照：对于每个日期与（hospital, department）组合，找到不晚于当日 20:00 的最新记录；若没有任何早于 20:00 的记录，则返回空/标注或使用最近记录并在返回中加 `note`。

5) 主数据字典：提取唯一的 region/subregion/hospital/department 列表并生成 ID 对照表，用于前端筛选器。

6) 验证样例与单元检查：
   - 确认每天样本覆盖率（有多少医院/科室在 20:00 有数据）
   - 检查 `total_beds` 是否随时间变动（若会变动，是否按最新记录或按平均值处理）
   - 检查异常值（负数、超大值、null）

7) 输出 API 数据格式：生成用于 API 的 JSON 或写入时序 DB（例如 PostgreSQL、ClickHouse），并按 API 需要做聚合/分组。

如果你希望我来处理 Excel（解析/清洗并生成 mock API 数据），请告诉我：
- 是否可以把 `hospital_bed_usage_data.xlsx` 上传到仓库（或告诉我路径），或让我在当前仓库中读取？
- 你是否有主数据字典（region/hospital/department 的 ID 映射）？

我也可以提供一个用于处理 Excel 的 Python 脚本（使用 `pandas`），完成第 1-5 步并生成示例 JSON/CSV，供后端加载。

---

## 7) 验收建议（对接后端后）
- 后端返回示例数据与真实数据进行前端对接测试；
- 前端用 mock 数据验证图表、交叉表、下钻与筛选联动；
- 验收时检查时间点 20:00 的定义与结果一致性、聚合公式一致性、异常处理与空状态显示。

---

文件结束。