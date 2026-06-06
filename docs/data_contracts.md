API 与数据契约（示例）

1) GET /api/metrics
- 描述：返回聚合指标（时间序列或分组聚合）。
- 参数：group_by=region|hospital|department, start=ISO8601, end=ISO8601, page, limit
- 返回示例：
{
  "time_series": [{"timestamp":"2026-06-06T10:00:00Z","group_keys":{"department":"ER"},"total_beds":50,"occupied_beds":45,"free_beds":5,"occupancy_rate":0.9}],
  "page":1,"limit":100
}

2) GET /api/beds
- 描述：返回床位清单与当前状态
- 参数：hospital, department, floor, status=free|occupied, page, limit
- 返回示例：
{
  "beds": [{"bed_id":"H1|F2|R101|B01","hospital":"H1","department":"ER","floor":"F2","room":"R101","bed_no":"B01","status":"occupied","admit_time":"2026-06-05T08:00:00Z","projected_discharge_time":"2026-06-07T10:00:00Z"}],
  "page":1,"limit":50
}

3) GET /api/export
- 描述：按筛选导出 CSV 或 JSON 包
- 参数：format=csv|json, same filters as /api/beds
- 实现注意：CSV 使用流式响应（chunked response），避免内存峰值；设置 Content-Disposition attachment; filename=export.csv

分页策略
- Demo：使用 page (从 1 开始) + limit（默认 50）。大数据场景建议改为 cursor-based 分页。

CSV 字段建议（列顺序示例）
- bed_id,hospital,department,floor,room,bed_no,status,admit_time,projected_discharge_time,patient_type

床位分布数据格式建议
- 若无坐标，按 room/floor 聚合展示；若有坐标，字段示例：{"bed_id":"...","room":"R101","floor":"F2","x":123,"y":45,"svg_template":"floor_A.svg"}

安全与权限（基线）
- 使用 JWT，角色字段 role: admin|user；导出权限需 admin 或 export 权限。
- 记录日志：user_id, endpoint, params, timestamp（用于后续审计）。

导出注意事项
- 若导出可能包含敏感信息，后续需追加脱敏规则；当前 Demo 不做脱敏。

