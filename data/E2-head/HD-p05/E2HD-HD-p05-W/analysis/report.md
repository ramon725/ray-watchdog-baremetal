# 轮次判读 E2HD-HD-p05-W（E2-head/HEAD，W 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796028303.351452（16:45:03.351，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 16:45:16.000 | 12.649 |
| t_proc | 16:45:20.896 | 17.545 |
| t_join | 16:45:20.919 | 17.568 |
| t_stable | 16:46:05.919 | 62.568 |
| t_head_down | 16:44:57.656 | -5.695 |
| t_head_ready | 16:45:02.913 | -0.438 |

- t_detect 来源: watchdog loop: [2026年 11月 30日 星期一 16:45:16 CST] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 16:45:16.676
- t_stable（稳定窗完成时刻）: 16:46:05.919；窗起点 16:45:20.919；窗内读数 45
- old_node_id: 6104a6e0d9f7e2bd32a27cdb01ec49bad6f3d70fab64cd41fe02af65
- new_node_id（稳定/末化身）: a1bee1df9a073b5de517a82277f40a50dc8c4cd090d2f2f1c2ba872b；首个入池化身: a1bee1df9a073b5de517a82277f40a50dc8c4cd090d2f2f1c2ba872b（t_join）
- 新 PID: ['4087158']；注入前 PID: ['4071044']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（5 条，详见 events.json）
- 16:45:02.913 [gcs/alive_flip] (True, '6104a6e0d9f7e2bd32a27cdb01ec49bad6f3d70fab64cd41fe02af65') -> (False, None)
- 16:45:14.569 [sampler/pid_exit] ['4071044']
- 16:45:16.000 [watchdog/loop] [2026年 11月 30日 星期一 16:45:16 CST] loop: raylet dead -> clean restart
- 16:45:20.896 [sampler/pid_new] ['4087158']
- 16:45:20.919 [gcs/alive_flip] (False, None) -> (True, 'a1bee1df9a073b5de517a82277f40a50dc8c4cd090d2f2f1c2ba872b')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | a1bee1df | 16:45:20.919 | 未判死（末 alive 16:49:02.972） | 222.053 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
