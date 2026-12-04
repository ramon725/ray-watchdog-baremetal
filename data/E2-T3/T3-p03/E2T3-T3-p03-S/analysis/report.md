# 轮次判读 E2T3-T3-p03-S（E2-T3/T3，S 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1796016925.870323（13:35:25.870，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 13:35:30.000 | 4.130 |
| t_proc | 13:35:32.584 | 6.715 |
| t_join | 13:35:33.540 | 7.670 |
| t_stable | 13:36:18.540 | 52.670 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: journal_baseline: 2026-11-30T13:35:30+08:00 shnu-dhlab010 systemd[1]: ray-worker-baseline.service: Scheduled restart job, restart counter is at 1.
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 13:36:18.540；窗起点 13:35:33.540；窗内读数 45
- old_node_id: 5ba0e885b427980941dc3f8b1ffb26dfd5c0889e986d7be9a5900eeb
- new_node_id（稳定/末化身）: 02d10fc769408ea0d80774a29efeba5fe37e24d417cd0fbbbb204ba4；首个入池化身: 02d10fc769408ea0d80774a29efeba5fe37e24d417cd0fbbbb204ba4（t_join）
- 新 PID: ['3931457']；注入前 PID: ['3921171']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（3 条，详见 events.json）
- 13:35:26.216 [sampler/pid_exit] ['3921171']
- 13:35:32.584 [sampler/pid_new] ['3931457']
- 13:35:33.540 [gcs/alive_flip] (True, '5ba0e885b427980941dc3f8b1ffb26dfd5c0889e986d7be9a5900eeb') -> (True, '02d10fc769408ea0d80774a29efeba5fe37e24d417cd0fbbbb204ba4')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 02d10fc7 | 13:35:33.540 | 未判死（末 alive 13:39:25.599） | 232.059 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
