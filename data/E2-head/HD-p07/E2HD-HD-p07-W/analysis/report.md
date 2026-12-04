# 轮次判读 E2HD-HD-p07-W（E2-head/HEAD，W 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796043900.229842（21:05:00.229，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 21:05:51.000 | 50.770 |
| t_proc | 21:05:56.432 | 56.203 |
| t_join | 21:05:56.254 | 56.025 |
| t_stable | 21:06:41.254 | 101.025 |
| t_head_down | 21:04:54.003 | -6.227 |
| t_head_ready | 21:05:00.245 | 0.016 |

- t_detect 来源: watchdog loop: [2026年 11月 30日 星期一 21:05:51 CST] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 21:05:52.240
- t_stable（稳定窗完成时刻）: 21:06:41.254；窗起点 21:05:56.254；窗内读数 45
- old_node_id: 81cf3cde9bf3d4f1284db0535b836fa0eea09e2cfac29c613c0cfaca
- new_node_id（稳定/末化身）: 118b4e38cd20e403765b47bb4ef364528ddfdd73cf69c4f093eeb5f9；首个入池化身: 118b4e38cd20e403765b47bb4ef364528ddfdd73cf69c4f093eeb5f9（t_join）
- 新 PID: ['138246']；注入前 PID: ['64948']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（5 条，详见 events.json）
- 21:05:00.245 [gcs/alive_flip] (True, '81cf3cde9bf3d4f1284db0535b836fa0eea09e2cfac29c613c0cfaca') -> (False, None)
- 21:05:44.822 [sampler/pid_exit] ['64948']
- 21:05:51.000 [watchdog/loop] [2026年 11月 30日 星期一 21:05:51 CST] loop: raylet dead -> clean restart
- 21:05:56.254 [gcs/alive_flip] (False, None) -> (True, '118b4e38cd20e403765b47bb4ef364528ddfdd73cf69c4f093eeb5f9')
- 21:05:56.432 [sampler/pid_new] ['138246']

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 118b4e38 | 21:05:56.254 | 未判死（末 alive 21:09:00.284） | 184.030 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
