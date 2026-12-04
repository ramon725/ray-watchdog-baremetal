# 轮次判读 E2HD-HD-p01-S（E2-head/HEAD，S 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1796023158.375945（15:19:18.375，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect |  |  |
| t_proc | 15:19:25.820 | 7.444 |
| t_join | 15:19:26.460 | 8.085 |
| t_stable | 15:20:11.460 | 53.085 |
| t_head_down | 15:19:12.186 | -6.189 |
| t_head_ready | 15:19:18.457 | 0.081 |

- t_detect 来源: 无
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 15:20:11.460；窗起点 15:19:26.460；窗内读数 45
- old_node_id: 862c884a91c67701dae50b4c5fcf6abcfd71f386b91d23e6b06711a8
- new_node_id（稳定/末化身）: 4efb6b63ecc1c9f0356ee0cc18066a934b5facf9b9d8b477e4888f39；首个入池化身: 4efb6b63ecc1c9f0356ee0cc18066a934b5facf9b9d8b477e4888f39（t_join）
- 新 PID: ['4031908']；注入前 PID: ['4021289']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（4 条，详见 events.json）
- 15:19:18.424 [sampler/pid_exit] ['4021289']
- 15:19:18.457 [gcs/alive_flip] (True, '862c884a91c67701dae50b4c5fcf6abcfd71f386b91d23e6b06711a8') -> (False, None)
- 15:19:25.820 [sampler/pid_new] ['4031908']
- 15:19:26.460 [gcs/alive_flip] (False, None) -> (True, '4efb6b63ecc1c9f0356ee0cc18066a934b5facf9b9d8b477e4888f39')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 4efb6b63 | 15:19:26.460 | 未判死（末 alive 15:23:18.511） | 232.051 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
