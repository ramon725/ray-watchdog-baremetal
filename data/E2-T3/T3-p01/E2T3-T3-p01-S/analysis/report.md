# 轮次判读 E2T3-T3-p01-S（E2-T3/T3，S 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1795781941.370935（20:19:01.370，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 20:19:06.000 | 4.629 |
| t_proc | 20:19:08.610 | 7.240 |
| t_join | 20:19:09.177 | 7.806 |
| t_stable | 20:19:54.177 | 52.806 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: journal_baseline: 2026-11-27T20:19:06+08:00 shnu-dhlab010 systemd[1]: ray-worker-baseline.service: Scheduled restart job, restart counter is at 1.
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 20:19:54.177；窗起点 20:19:09.177；窗内读数 45
- old_node_id: 44f66b973ef2400d792493b9eaf476d9b8eb5da325fe482e2fccb022
- new_node_id（稳定/末化身）: 359f2aabce4e0311b65e5a86607c345ff49a9854bc34d613357a0597；首个入池化身: 359f2aabce4e0311b65e5a86607c345ff49a9854bc34d613357a0597（t_join）
- 新 PID: ['462107']；注入前 PID: ['451622']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（3 条，详见 events.json）
- 20:19:02.293 [sampler/pid_exit] ['451622']
- 20:19:08.610 [sampler/pid_new] ['462107']
- 20:19:09.177 [gcs/alive_flip] (True, '44f66b973ef2400d792493b9eaf476d9b8eb5da325fe482e2fccb022') -> (True, '359f2aabce4e0311b65e5a86607c345ff49a9854bc34d613357a0597')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 359f2aab | 20:19:09.177 | 未判死（末 alive 20:23:01.225） | 232.049 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
