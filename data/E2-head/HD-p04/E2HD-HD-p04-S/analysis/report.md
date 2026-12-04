# 轮次判读 E2HD-HD-p04-S（E2-head/HEAD，S 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1796045961.101176（21:39:21.101，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect |  |  |
| t_proc | 21:39:27.314 | 6.213 |
| t_join | 21:39:28.172 | 7.072 |
| t_stable | 21:40:13.172 | 52.072 |
| t_head_down | 21:39:14.930 | -6.171 |
| t_head_ready | 21:39:21.171 | 0.070 |

- t_detect 来源: 无
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 21:40:13.172；窗起点 21:39:28.172；窗内读数 45
- old_node_id: 372b54e55ec9a68d46f9e9281cb895b93cb8c21e7e9bbd89e1448ae3
- new_node_id（稳定/末化身）: 8729626db523a09cbe10bc44bdf5b5e1eb99b52c7208bd06a1ec2e8c；首个入池化身: 8729626db523a09cbe10bc44bdf5b5e1eb99b52c7208bd06a1ec2e8c（t_join）
- 新 PID: ['199550']；注入前 PID: ['189129']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（4 条，详见 events.json）
- 21:39:21.171 [gcs/alive_flip] (True, '372b54e55ec9a68d46f9e9281cb895b93cb8c21e7e9bbd89e1448ae3') -> (False, None)
- 21:39:22.029 [sampler/pid_exit] ['189129']
- 21:39:27.314 [sampler/pid_new] ['199550']
- 21:39:28.172 [gcs/alive_flip] (False, None) -> (True, '8729626db523a09cbe10bc44bdf5b5e1eb99b52c7208bd06a1ec2e8c')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 8729626d | 21:39:28.172 | 未判死（末 alive 21:43:21.222） | 233.049 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
