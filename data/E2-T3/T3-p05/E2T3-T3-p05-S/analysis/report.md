# 轮次判读 E2T3-T3-p05-S（E2-T3/T3，S 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796007666.949957（11:01:06.949，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 11:01:07.000 | 0.050 |
| t_proc | 11:01:14.868 | 7.919 |
| t_join | 11:01:15.406 | 8.457 |
| t_stable | 11:02:00.406 | 53.457 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: journal_baseline: 2026-11-30T11:01:07+08:00 shnu-dhlab009 systemd[1]: ray-worker-baseline.service: Main process exited, code=exited, status=1/FAILURE
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 11:02:00.406；窗起点 11:01:15.406；窗内读数 45
- old_node_id: 99423e5d5fd7fddac806a28ab3f37aeddae7134dde049c8ebddd96a0
- new_node_id（稳定/末化身）: 598dc8772904dceea85553926ce2e964acc3954f6d732115d2ad4570；首个入池化身: 598dc8772904dceea85553926ce2e964acc3954f6d732115d2ad4570（t_join）
- 新 PID: ['3757981']；注入前 PID: ['3747705']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（3 条，详见 events.json）
- 11:01:08.523 [sampler/pid_exit] ['3747705']
- 11:01:14.868 [sampler/pid_new] ['3757981']
- 11:01:15.406 [gcs/alive_flip] (True, '99423e5d5fd7fddac806a28ab3f37aeddae7134dde049c8ebddd96a0') -> (True, '598dc8772904dceea85553926ce2e964acc3954f6d732115d2ad4570')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 598dc877 | 11:01:15.406 | 未判死（末 alive 11:05:06.452） | 231.045 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
