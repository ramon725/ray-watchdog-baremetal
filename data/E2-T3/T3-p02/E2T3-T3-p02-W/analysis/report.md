# 轮次判读 E2T3-T3-p02-W（E2-T3/T3，W 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1796012737.909260（12:25:37.909，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 12:25:46.000 | 8.091 |
| t_proc | 12:25:50.767 | 12.858 |
| t_join | 12:25:51.572 | 13.664 |
| t_stable | 12:26:36.572 | 58.664 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: watchdog loop: [Mon Nov 30 12:25:46 PM CST 2026] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 12:25:47.600
- t_stable（稳定窗完成时刻）: 12:26:36.572；窗起点 12:25:51.572；窗内读数 45
- old_node_id: c47b8536296c3dd9e4ab8e60301cfb437c51b903688ac0e892de7648
- new_node_id（稳定/末化身）: f53dc9430db551b522a89a0ab0bb96fc4df9e745e0a34af907485acc；首个入池化身: f53dc9430db551b522a89a0ab0bb96fc4df9e745e0a34af907485acc（t_join）
- 新 PID: ['3865251']；注入前 PID: ['3854789']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（5 条，详见 events.json）
- 12:25:38.096 [sampler/pid_exit] ['3854789']
- 12:25:46.000 [watchdog/loop] [Mon Nov 30 12:25:46 PM CST 2026] loop: raylet dead -> clean restart
- 12:25:50.572 [gcs/alive_flip] (True, 'c47b8536296c3dd9e4ab8e60301cfb437c51b903688ac0e892de7648') -> (False, 'c47b8536296c3dd9e4ab8e60301cfb437c51b903688ac0e892de7648')
- 12:25:50.767 [sampler/pid_new] ['3865251']
- 12:25:51.572 [gcs/alive_flip] (False, 'c47b8536296c3dd9e4ab8e60301cfb437c51b903688ac0e892de7648') -> (True, 'f53dc9430db551b522a89a0ab0bb96fc4df9e745e0a34af907485acc')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | f53dc943 | 12:25:51.572 | 未判死（末 alive 12:29:37.626） | 226.054 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
