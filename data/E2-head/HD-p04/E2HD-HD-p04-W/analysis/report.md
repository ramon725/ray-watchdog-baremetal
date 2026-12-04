# 轮次判读 E2HD-HD-p04-W（E2-head/HEAD，W 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1796046990.593957（21:56:30.593，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 21:56:43.000 | 12.406 |
| t_proc | 21:56:47.393 | 16.799 |
| t_join | 21:56:47.653 | 17.060 |
| t_stable | 21:57:32.653 | 62.060 |
| t_head_down | 21:56:24.389 | -6.204 |
| t_head_ready | 21:56:30.651 | 0.058 |

- t_detect 来源: watchdog loop: [Mon Nov 30 09:56:43 PM CST 2026] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 21:56:44.241
- t_stable（稳定窗完成时刻）: 21:57:32.653；窗起点 21:56:47.653；窗内读数 45
- old_node_id: 1dee3e3afa6babfb609c38b0e0878ee9a944910d46657f2d71ddb929
- new_node_id（稳定/末化身）: dfad9d092d0b6e0172be324f8d19f3817f11476c92a40e005610bc0d；首个入池化身: dfad9d092d0b6e0172be324f8d19f3817f11476c92a40e005610bc0d（t_join）
- 新 PID: ['217605']；注入前 PID: ['206960']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（7 条，详见 events.json）
- 21:56:29.425 [sampler/pid_exit] ['206960']
- 21:56:30.482 [sampler/pid_new] ['206960']
- 21:56:30.651 [gcs/alive_flip] (True, '1dee3e3afa6babfb609c38b0e0878ee9a944910d46657f2d71ddb929') -> (False, None)
- 21:56:31.534 [sampler/pid_exit] ['206960']
- 21:56:43.000 [watchdog/loop] [Mon Nov 30 09:56:43 PM CST 2026] loop: raylet dead -> clean restart
- 21:56:47.393 [sampler/pid_new] ['217605']
- 21:56:47.653 [gcs/alive_flip] (False, None) -> (True, 'dfad9d092d0b6e0172be324f8d19f3817f11476c92a40e005610bc0d')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | dfad9d09 | 21:56:47.653 | 未判死（末 alive 22:00:30.704） | 223.051 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
