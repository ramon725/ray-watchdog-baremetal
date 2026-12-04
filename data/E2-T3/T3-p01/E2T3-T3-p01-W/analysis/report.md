# 轮次判读 E2T3-T3-p01-W（E2-T3/T3，W 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1795780933.442243（20:02:13.442，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 20:02:22.000 | 8.558 |
| t_proc | 20:02:27.214 | 13.772 |
| t_join | 20:02:26.943 | 13.501 |
| t_stable | 20:03:11.943 | 58.501 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: watchdog loop: [Fri Nov 27 08:02:22 PM CST 2026] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 20:02:22.983
- t_stable（稳定窗完成时刻）: 20:03:11.943；窗起点 20:02:26.943；窗内读数 45
- old_node_id: 70df009bd32e08becd3fdb0b4e647a3443066f5703595f92163b3902
- new_node_id（稳定/末化身）: 99ba4fa22787bc1f1821b999fe307a1d5985170c6559b857e668062e；首个入池化身: 99ba4fa22787bc1f1821b999fe307a1d5985170c6559b857e668062e（t_join）
- 新 PID: ['443925']；注入前 PID: ['234719']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（4 条，详见 events.json）
- 20:02:13.481 [sampler/pid_exit] ['234719']
- 20:02:22.000 [watchdog/loop] [Fri Nov 27 08:02:22 PM CST 2026] loop: raylet dead -> clean restart
- 20:02:26.943 [gcs/alive_flip] (True, '70df009bd32e08becd3fdb0b4e647a3443066f5703595f92163b3902') -> (True, '99ba4fa22787bc1f1821b999fe307a1d5985170c6559b857e668062e')
- 20:02:27.214 [sampler/pid_new] ['443925']

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 99ba4fa2 | 20:02:26.943 | 未判死（末 alive 20:06:13.001） | 226.058 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
