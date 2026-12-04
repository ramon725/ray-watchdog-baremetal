# 轮次判读 E2T3-T3-p06-S（E2-T3/T3，S 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796010711.364811（11:51:51.364，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 11:51:52.000 | 0.635 |
| t_proc | 11:51:59.616 | 8.252 |
| t_join | 11:52:04.130 | 12.766 |
| t_stable | 11:52:49.130 | 57.766 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: journal_baseline: 2026-11-30T11:51:52+08:00 shnu-dhlab009 systemd[1]: ray-worker-baseline.service: Main process exited, code=exited, status=1/FAILURE
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 11:52:49.130；窗起点 11:52:04.130；窗内读数 45
- old_node_id: 9d323d1c83477b1fcd47ded3f2095b456fee576a4d69cc84dcf529cd
- new_node_id（稳定/末化身）: a6be9348e33b241a2774f360165d48794cd68c6e3ee67cb6ec7338b6；首个入池化身: a6be9348e33b241a2774f360165d48794cd68c6e3ee67cb6ec7338b6（t_join）
- 新 PID: ['3809856']；注入前 PID: ['3799351']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（3 条，详见 events.json）
- 11:51:53.303 [sampler/pid_exit] ['3799351']
- 11:51:59.616 [sampler/pid_new] ['3809856']
- 11:52:04.130 [gcs/alive_flip] (True, '9d323d1c83477b1fcd47ded3f2095b456fee576a4d69cc84dcf529cd') -> (True, 'a6be9348e33b241a2774f360165d48794cd68c6e3ee67cb6ec7338b6')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | a6be9348 | 11:52:04.130 | 未判死（末 alive 11:55:51.184） | 227.054 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
