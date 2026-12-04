# 轮次判读 E2T3-T3-p02-S（E2-T3/T3，S 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1796011720.880440（12:08:40.880，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 12:08:41.000 | 0.120 |
| t_proc | 12:08:49.014 | 8.134 |
| t_join | 12:08:49.345 | 8.465 |
| t_stable | 12:09:34.345 | 53.465 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: journal_baseline: 2026-11-30T12:08:41+08:00 shnu-dhlab010 systemd[1]: ray-worker-baseline.service: Main process exited, code=exited, status=1/FAILURE
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 12:09:34.345；窗起点 12:08:49.345；窗内读数 45
- old_node_id: 359f2aabce4e0311b65e5a86607c345ff49a9854bc34d613357a0597
- new_node_id（稳定/末化身）: 7e323cbcbfce379ef371b0157694963a52ab4d52783d7a09d7fad8ca；首个入池化身: 7e323cbcbfce379ef371b0157694963a52ab4d52783d7a09d7fad8ca（t_join）
- 新 PID: ['3847479']；注入前 PID: ['462107']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（3 条，详见 events.json）
- 12:08:41.626 [sampler/pid_exit] ['462107']
- 12:08:49.014 [sampler/pid_new] ['3847479']
- 12:08:49.345 [gcs/alive_flip] (True, '359f2aabce4e0311b65e5a86607c345ff49a9854bc34d613357a0597') -> (True, '7e323cbcbfce379ef371b0157694963a52ab4d52783d7a09d7fad8ca')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 7e323cbc | 12:08:49.345 | 未判死（末 alive 12:12:40.392） | 231.047 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
