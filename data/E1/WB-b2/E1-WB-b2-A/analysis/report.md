# 轮次判读 E1-WB-b2-A（E1/A，W 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1795770294.711517（17:04:54.711，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect |  |  |
| t_proc |  |  |
| t_join |  |  |
| t_stable | 17:05:40.495 | 45.784 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: 无
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 17:05:40.495；窗起点 17:04:55.495；窗内读数 45
- old_node_id: ab8e4db5adb6e3f4a219c15c49173692c101ccce74237dcc1f1beba0
- new_node_id（稳定/末化身）: ab8e4db5adb6e3f4a219c15c49173692c101ccce74237dcc1f1beba0（NO_REJOIN，按旧 NodeID 判）；首个入池化身: None（t_join）
- 新 PID: []；注入前 PID: ['269486']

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
