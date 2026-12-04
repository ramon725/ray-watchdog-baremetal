# 轮次判读 E2HD-HD-p07-S（E2-head/HEAD，S 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796044930.643778（21:22:10.643，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect |  |  |
| t_proc | 21:22:18.409 | 7.766 |
| t_join | 21:22:18.693 | 8.050 |
| t_stable | 21:23:03.693 | 53.050 |
| t_head_down | 21:22:04.445 | -6.199 |
| t_head_ready | 21:22:10.692 | 0.049 |

- t_detect 来源: 无
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 21:23:03.693；窗起点 21:22:18.693；窗内读数 45
- old_node_id: 9142f41a1b17addb3db529198ab236fcf9041028c3d9ee30950711ec
- new_node_id（稳定/末化身）: 83159b7a9f8862c3fd64e049ac2e29a073e602e8bc28db68c58e3e1c；首个入池化身: 83159b7a9f8862c3fd64e049ac2e29a073e602e8bc28db68c58e3e1c（t_join）
- 新 PID: ['156115']；注入前 PID: ['145535']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（4 条，详见 events.json）
- 21:22:10.692 [gcs/alive_flip] (True, '9142f41a1b17addb3db529198ab236fcf9041028c3d9ee30950711ec') -> (False, None)
- 21:22:10.980 [sampler/pid_exit] ['145535']
- 21:22:18.409 [sampler/pid_new] ['156115']
- 21:22:18.693 [gcs/alive_flip] (False, None) -> (True, '83159b7a9f8862c3fd64e049ac2e29a073e602e8bc28db68c58e3e1c')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 83159b7a | 21:22:18.693 | 未判死（末 alive 21:26:10.746） | 232.053 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
