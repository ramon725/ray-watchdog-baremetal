# 轮次判读 E2HD-HD-p06-W（E2-head/HEAD，W 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796027282.112168（16:28:02.112，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 16:28:10.000 | 7.888 |
| t_proc | 16:28:14.427 | 12.315 |
| t_join | 16:28:14.426 | 12.315 |
| t_stable | 16:28:59.426 | 57.315 |
| t_head_down | 16:27:56.168 | -5.943 |
| t_head_ready | 16:28:01.422 | -0.690 |

- t_detect 来源: watchdog loop: [2026年 11月 30日 星期一 16:28:10 CST] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 16:28:11.264
- t_stable（稳定窗完成时刻）: 16:28:59.426；窗起点 16:28:14.426；窗内读数 45
- old_node_id: e690892696bd0e73bcbdaa970cfcab321216139fd79c2ef4d5c7a76f
- new_node_id（稳定/末化身）: 6104a6e0d9f7e2bd32a27cdb01ec49bad6f3d70fab64cd41fe02af65；首个入池化身: 6104a6e0d9f7e2bd32a27cdb01ec49bad6f3d70fab64cd41fe02af65（t_join）
- 新 PID: ['4071044']；注入前 PID: ['4060425']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（5 条，详见 events.json）
- 16:28:01.422 [gcs/alive_flip] (True, 'e690892696bd0e73bcbdaa970cfcab321216139fd79c2ef4d5c7a76f') -> (False, None)
- 16:28:02.781 [sampler/pid_exit] ['4060425']
- 16:28:10.000 [watchdog/loop] [2026年 11月 30日 星期一 16:28:10 CST] loop: raylet dead -> clean restart
- 16:28:14.426 [gcs/alive_flip] (False, None) -> (True, '6104a6e0d9f7e2bd32a27cdb01ec49bad6f3d70fab64cd41fe02af65')
- 16:28:14.427 [sampler/pid_new] ['4071044']

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 6104a6e0 | 16:28:14.426 | 未判死（末 alive 16:32:01.478） | 227.051 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
