# 轮次判读 E1-WA-b2-C（E1/C，W 组，192.168.2.20）

- 结局: **SCENARIO_NOT_REALIZED**
- t0 = 1795762945.964563（15:02:25.964，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 标记
- SCENARIO_NOT_REALIZED: C 窗内无判死且无新 NodeID（policy 不切断已建连接，零效应）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect |  |  |
| t_proc |  |  |
| t_join |  |  |
| t_stable | 15:03:11.850 | 45.886 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: 无
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 15:03:11.850；窗起点 15:02:26.850；窗内读数 45
- old_node_id: b39a742e5c0809ce96a73f8ddeb6d653233f9b3cce1bf556b71fd34a
- new_node_id（稳定/末化身）: b39a742e5c0809ce96a73f8ddeb6d653233f9b3cce1bf556b71fd34a（NO_REJOIN，按旧 NodeID 判）；首个入池化身: None（t_join）
- 新 PID: []；注入前 PID: ['4142977']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（0 条，详见 events.json）

## 入池化身轨迹（逐循环编号，协议 §5；共 0 个化身）

（窗内无新 NodeID 入池事件）

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
