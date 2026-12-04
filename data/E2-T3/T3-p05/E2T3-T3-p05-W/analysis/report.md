# 轮次判读 E2T3-T3-p05-W（E2-T3/T3，W 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796008683.900397（11:18:03.900，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 11:18:12.000 | 8.100 |
| t_proc | 11:18:16.744 | 12.844 |
| t_join | 11:18:17.638 | 13.738 |
| t_stable | 11:19:02.638 | 58.738 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: watchdog loop: [2026年 11月 30日 星期一 11:18:12 CST] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 11:18:13.593
- t_stable（稳定窗完成时刻）: 11:19:02.638；窗起点 11:18:17.638；窗内读数 45
- old_node_id: 7bcfc6fe24e6783f9af15bc5611cfdfe23d71279a93f066aa6243df5
- new_node_id（稳定/末化身）: 2c9af7720fcd7de5fa58265883c90aeabddd309fa838a6e39724125b；首个入池化身: 2c9af7720fcd7de5fa58265883c90aeabddd309fa838a6e39724125b（t_join）
- 新 PID: ['3775716']；注入前 PID: ['3765097']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（5 条，详见 events.json）
- 11:18:04.068 [sampler/pid_exit] ['3765097']
- 11:18:12.000 [watchdog/loop] [2026年 11月 30日 星期一 11:18:12 CST] loop: raylet dead -> clean restart
- 11:18:16.635 [gcs/alive_flip] (True, '7bcfc6fe24e6783f9af15bc5611cfdfe23d71279a93f066aa6243df5') -> (False, '7bcfc6fe24e6783f9af15bc5611cfdfe23d71279a93f066aa6243df5')
- 11:18:16.744 [sampler/pid_new] ['3775716']
- 11:18:17.638 [gcs/alive_flip] (False, '7bcfc6fe24e6783f9af15bc5611cfdfe23d71279a93f066aa6243df5') -> (True, '2c9af7720fcd7de5fa58265883c90aeabddd309fa838a6e39724125b')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 2c9af772 | 11:18:17.638 | 未判死（末 alive 11:22:03.698） | 226.060 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
