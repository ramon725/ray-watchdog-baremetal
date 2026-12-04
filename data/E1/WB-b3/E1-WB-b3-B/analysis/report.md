# 轮次判读 E1-WB-b3-B（E1/B，W 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1795768645.800683（16:37:25.800，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect |  |  |
| t_proc | 16:37:27.044 | 1.244 |
| t_join | 16:37:27.154 | 1.354 |
| t_stable | 16:38:12.154 | 46.354 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: 无
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 16:38:12.154；窗起点 16:37:27.154；窗内读数 45
- old_node_id: fa114ede10ec74360827c3ec114541a0be1f869ce12636f9d9df4b0b
- new_node_id（稳定/末化身）: 8042e66ff094f7f47fba5da22265a2f53d0de1af49413177fde19e80；首个入池化身: 8042e66ff094f7f47fba5da22265a2f53d0de1af49413177fde19e80（t_join）
- 新 PID: ['247034']；注入前 PID: ['240795']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（4 条，详见 events.json）
- 16:37:26.000 [sampler/pid_exit] ['240795']
- 16:37:26.154 [gcs/alive_flip] (True, 'fa114ede10ec74360827c3ec114541a0be1f869ce12636f9d9df4b0b') -> (False, 'fa114ede10ec74360827c3ec114541a0be1f869ce12636f9d9df4b0b')
- 16:37:27.044 [sampler/pid_new] ['247034']
- 16:37:27.154 [gcs/alive_flip] (False, 'fa114ede10ec74360827c3ec114541a0be1f869ce12636f9d9df4b0b') -> (True, '8042e66ff094f7f47fba5da22265a2f53d0de1af49413177fde19e80')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 8042e66f | 16:37:27.154 | 未判死（末 alive 16:39:25.185） | 118.030 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
