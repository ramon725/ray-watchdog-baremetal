# 轮次判读 E2T3-T3-p03-W（E2-T3/T3，W 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1796015907.260622（13:18:27.260，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 13:18:41.000 | 13.739 |
| t_proc | 13:18:44.767 | 17.507 |
| t_join | 13:18:45.323 | 18.062 |
| t_stable | 13:19:30.323 | 63.062 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: watchdog loop: [Mon Nov 30 01:18:41 PM CST 2026] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 13:18:41.581
- t_stable（稳定窗完成时刻）: 13:19:30.323；窗起点 13:18:45.323；窗内读数 45
- old_node_id: f53dc9430db551b522a89a0ab0bb96fc4df9e745e0a34af907485acc
- new_node_id（稳定/末化身）: 54714b6e7a517a7d86b2245781ad163870620ac503faa4a06b2f013c；首个入池化身: 54714b6e7a517a7d86b2245781ad163870620ac503faa4a06b2f013c（t_join）
- 新 PID: ['3913293']；注入前 PID: ['3865251']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（5 条，详见 events.json）
- 13:18:27.809 [sampler/pid_exit] ['3865251']
- 13:18:40.324 [gcs/alive_flip] (True, 'f53dc9430db551b522a89a0ab0bb96fc4df9e745e0a34af907485acc') -> (False, 'f53dc9430db551b522a89a0ab0bb96fc4df9e745e0a34af907485acc')
- 13:18:41.000 [watchdog/loop] [Mon Nov 30 01:18:41 PM CST 2026] loop: raylet dead -> clean restart
- 13:18:44.767 [sampler/pid_new] ['3913293']
- 13:18:45.323 [gcs/alive_flip] (False, 'f53dc9430db551b522a89a0ab0bb96fc4df9e745e0a34af907485acc') -> (True, '54714b6e7a517a7d86b2245781ad163870620ac503faa4a06b2f013c')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 54714b6e | 13:18:45.323 | 未判死（末 alive 13:22:26.363） | 221.041 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
