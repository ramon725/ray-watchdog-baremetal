# 轮次判读 E2T3-T3-p07-W（E2-T3/T3，W 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796020985.880917（14:43:05.880，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 14:43:09.000 | 3.119 |
| t_proc | 14:43:13.971 | 8.091 |
| t_join | 14:43:19.454 | 13.574 |
| t_stable | 14:44:04.454 | 58.574 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: watchdog loop: [2026年 11月 30日 星期一 14:43:09 CST] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 14:43:09.742
- t_stable（稳定窗完成时刻）: 14:44:04.454；窗起点 14:43:19.454；窗内读数 45
- old_node_id: d70cf31f1146b8338294fcfcd6739d0521d7d50476a529737f10a205
- new_node_id（稳定/末化身）: a189719ead772f4eefc838abc82fc8dd13affeacf8b2e4ef1dc70b8c；首个入池化身: a189719ead772f4eefc838abc82fc8dd13affeacf8b2e4ef1dc70b8c（t_join）
- 新 PID: ['3970778']；注入前 PID: ['3960141']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（4 条，详见 events.json）
- 14:43:06.563 [sampler/pid_exit] ['3960141']
- 14:43:09.000 [watchdog/loop] [2026年 11月 30日 星期一 14:43:09 CST] loop: raylet dead -> clean restart
- 14:43:13.971 [sampler/pid_new] ['3970778']
- 14:43:19.454 [gcs/alive_flip] (True, 'd70cf31f1146b8338294fcfcd6739d0521d7d50476a529737f10a205') -> (True, 'a189719ead772f4eefc838abc82fc8dd13affeacf8b2e4ef1dc70b8c')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | a189719e | 14:43:19.454 | 未判死（末 alive 14:47:05.505） | 226.051 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
