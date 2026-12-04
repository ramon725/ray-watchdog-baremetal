# 轮次判读 E2HD-HD-p03-W（E2-head/HEAD，W 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1796031389.430647（17:36:29.430，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 17:36:42.000 | 12.569 |
| t_proc | 17:36:46.470 | 17.040 |
| t_join | 17:36:47.365 | 17.934 |
| t_stable | 17:37:32.365 | 62.934 |
| t_head_down | 17:36:23.095 | -6.335 |
| t_head_ready | 17:36:29.360 | -0.070 |

- t_detect 来源: watchdog loop: [Mon Nov 30 05:36:42 PM CST 2026] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 17:36:43.302
- t_stable（稳定窗完成时刻）: 17:37:32.365；窗起点 17:36:47.365；窗内读数 45
- old_node_id: 9cf6969fde0e84ba854b419c8c225ae032671b263e40da6162d78cca
- new_node_id（稳定/末化身）: 8621e94750090676e7221a83e9d58faf07c48f177268655b657dc47e；首个入池化身: 8621e94750090676e7221a83e9d58faf07c48f177268655b657dc47e（t_join）
- 新 PID: ['4163185']；注入前 PID: ['4152543']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（5 条，详见 events.json）
- 17:36:29.360 [gcs/alive_flip] (True, '9cf6969fde0e84ba854b419c8c225ae032671b263e40da6162d78cca') -> (False, None)
- 17:36:29.499 [sampler/pid_exit] ['4152543']
- 17:36:42.000 [watchdog/loop] [Mon Nov 30 05:36:42 PM CST 2026] loop: raylet dead -> clean restart
- 17:36:46.470 [sampler/pid_new] ['4163185']
- 17:36:47.365 [gcs/alive_flip] (False, None) -> (True, '8621e94750090676e7221a83e9d58faf07c48f177268655b657dc47e')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 8621e947 | 17:36:47.365 | 未判死（末 alive 17:40:29.414） | 222.049 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
