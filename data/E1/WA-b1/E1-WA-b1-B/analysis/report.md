# 轮次判读 E1-WA-b1-B（E1/B，W 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1795764759.571752（15:32:39.571，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect |  |  |
| t_proc | 15:32:41.309 | 1.738 |
| t_join | 15:32:41.266 | 1.695 |
| t_stable | 15:33:26.266 | 46.695 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: 无
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 15:33:26.266；窗起点 15:32:41.266；窗内读数 45
- old_node_id: 00c7b336ac330f527c241d392ab1e9a4d2fe443f9c71eabc8f19e2bb
- new_node_id（稳定/末化身）: 4aa8119c6b939c7f6ed444dcd0e7ca3210b56bfce3d339d7c73186c0；首个入池化身: 4aa8119c6b939c7f6ed444dcd0e7ca3210b56bfce3d339d7c73186c0（t_join）
- 新 PID: ['193976']；注入前 PID: ['181828']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（4 条，详见 events.json）
- 15:32:40.266 [gcs/alive_flip] (True, '00c7b336ac330f527c241d392ab1e9a4d2fe443f9c71eabc8f19e2bb') -> (False, '00c7b336ac330f527c241d392ab1e9a4d2fe443f9c71eabc8f19e2bb')
- 15:32:40.267 [sampler/pid_exit] ['181828']
- 15:32:41.266 [gcs/alive_flip] (False, '00c7b336ac330f527c241d392ab1e9a4d2fe443f9c71eabc8f19e2bb') -> (True, '4aa8119c6b939c7f6ed444dcd0e7ca3210b56bfce3d339d7c73186c0')
- 15:32:41.309 [sampler/pid_new] ['193976']

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 4aa8119c | 15:32:41.266 | 未判死（末 alive 15:34:39.285） | 118.019 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
