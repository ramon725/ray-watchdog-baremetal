# 轮次判读 E2T3-T3-p08-W（E2-T3/T3，W 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796013879.361896（12:44:39.361，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 12:44:43.000 | 3.638 |
| t_proc | 12:44:47.697 | 8.336 |
| t_join | 12:44:53.847 | 14.486 |
| t_stable | 12:45:38.847 | 59.486 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: watchdog loop: [2026年 11月 30日 星期一 12:44:43 CST] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 12:44:44.527
- t_stable（稳定窗完成时刻）: 12:45:38.847；窗起点 12:44:53.847；窗内读数 45
- old_node_id: 2dc20cf9619c496ece87173cf34375e8894ba2d758c603c142cb3b67
- new_node_id（稳定/末化身）: d084acac4f3bfe13ee1ad31c73f86b207911e78d43f62a714a5c5be0；首个入池化身: d084acac4f3bfe13ee1ad31c73f86b207911e78d43f62a714a5c5be0（t_join）
- 新 PID: ['3859599']；注入前 PID: ['3847064']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（4 条，详见 events.json）
- 12:44:40.319 [sampler/pid_exit] ['3847064']
- 12:44:43.000 [watchdog/loop] [2026年 11月 30日 星期一 12:44:43 CST] loop: raylet dead -> clean restart
- 12:44:47.697 [sampler/pid_new] ['3859599']
- 12:44:53.847 [gcs/alive_flip] (True, '2dc20cf9619c496ece87173cf34375e8894ba2d758c603c142cb3b67') -> (True, 'd084acac4f3bfe13ee1ad31c73f86b207911e78d43f62a714a5c5be0')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | d084acac | 12:44:53.847 | 未判死（末 alive 12:48:38.904） | 225.057 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
