# 轮次判读 E2T3-T3-p04-W（E2-T3/T3，W 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1796018953.268560（14:09:13.268，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 14:09:22.000 | 8.731 |
| t_proc | 14:09:26.547 | 13.279 |
| t_join | 14:09:27.020 | 13.752 |
| t_stable | 14:10:12.020 | 58.752 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: watchdog loop: [Mon Nov 30 02:09:22 PM CST 2026] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 14:09:22.315
- t_stable（稳定窗完成时刻）: 14:10:12.020；窗起点 14:09:27.020；窗内读数 45
- old_node_id: 6b55226b80ecd43e6000ea9388753244f6a73a7fb6990a11268c459c
- new_node_id（稳定/末化身）: 58ded9a95101a9b96fb5b2635b754bc9bf832cdda095a429c64ea6e2；首个入池化身: 58ded9a95101a9b96fb5b2635b754bc9bf832cdda095a429c64ea6e2（t_join）
- 新 PID: ['3964908']；注入前 PID: ['3954425']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（5 条，详见 events.json）
- 14:09:13.845 [sampler/pid_exit] ['3954425']
- 14:09:22.000 [watchdog/loop] [Mon Nov 30 02:09:22 PM CST 2026] loop: raylet dead -> clean restart
- 14:09:26.021 [gcs/alive_flip] (True, '6b55226b80ecd43e6000ea9388753244f6a73a7fb6990a11268c459c') -> (False, '6b55226b80ecd43e6000ea9388753244f6a73a7fb6990a11268c459c')
- 14:09:26.547 [sampler/pid_new] ['3964908']
- 14:09:27.020 [gcs/alive_flip] (False, '6b55226b80ecd43e6000ea9388753244f6a73a7fb6990a11268c459c') -> (True, '58ded9a95101a9b96fb5b2635b754bc9bf832cdda095a429c64ea6e2')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 58ded9a9 | 14:09:27.020 | 未判死（末 alive 14:13:13.075） | 226.055 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
