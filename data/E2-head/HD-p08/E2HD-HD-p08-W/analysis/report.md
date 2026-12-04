# 轮次判读 E2HD-HD-p08-W（E2-head/HEAD，W 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796049046.441255（22:30:46.441，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 22:30:54.000 | 7.559 |
| t_proc | 22:30:58.962 | 12.521 |
| t_join | 22:30:58.596 | 12.155 |
| t_stable | 22:31:43.596 | 57.155 |
| t_head_down | 22:30:40.368 | -6.073 |
| t_head_ready | 22:30:45.594 | -0.846 |

- t_detect 来源: watchdog loop: [2026年 11月 30日 星期一 22:30:54 CST] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 22:30:54.750
- t_stable（稳定窗完成时刻）: 22:31:43.596；窗起点 22:30:58.596；窗内读数 45
- old_node_id: bac52d5cdf8d8de716cf92e58a4f2ca0f8e05557cbcc228dd2688f17
- new_node_id（稳定/末化身）: a60b9bc3d209be270ee7fa42d6fa215d7b41eb0be77131eab27f06d7；首个入池化身: a60b9bc3d209be270ee7fa42d6fa215d7b41eb0be77131eab27f06d7（t_join）
- 新 PID: ['220391']；注入前 PID: ['209777']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（7 条，详见 events.json）
- 22:30:45.257 [sampler/pid_exit] ['209777']
- 22:30:45.594 [gcs/alive_flip] (True, 'bac52d5cdf8d8de716cf92e58a4f2ca0f8e05557cbcc228dd2688f17') -> (False, None)
- 22:30:46.307 [sampler/pid_new] ['209777']
- 22:30:47.358 [sampler/pid_exit] ['209777']
- 22:30:54.000 [watchdog/loop] [2026年 11月 30日 星期一 22:30:54 CST] loop: raylet dead -> clean restart
- 22:30:58.596 [gcs/alive_flip] (False, None) -> (True, 'a60b9bc3d209be270ee7fa42d6fa215d7b41eb0be77131eab27f06d7')
- 22:30:58.962 [sampler/pid_new] ['220391']

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | a60b9bc3 | 22:30:58.596 | 未判死（末 alive 22:34:45.650） | 227.054 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
