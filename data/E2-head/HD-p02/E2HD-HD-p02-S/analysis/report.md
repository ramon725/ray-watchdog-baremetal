# 轮次判读 E2HD-HD-p02-S（E2-head/HEAD，S 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1796025217.430096（15:53:37.430，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect |  |  |
| t_proc | 15:53:44.933 | 7.503 |
| t_join | 15:53:45.446 | 8.016 |
| t_stable | 15:54:30.446 | 53.016 |
| t_head_down | 15:53:31.185 | -6.244 |
| t_head_ready | 15:53:37.443 | 0.014 |

- t_detect 来源: 无
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 15:54:30.446；窗起点 15:53:45.446；窗内读数 45
- old_node_id: 05e49cca008acd8fbfa18c15d8b7afd35c105e0930d52166f0df94cb
- new_node_id（稳定/末化身）: dae6a944cf20ee4fc6229aa443e2c9b38df0d0db06f133ca88683484；首个入池化身: dae6a944cf20ee4fc6229aa443e2c9b38df0d0db06f133ca88683484（t_join）
- 新 PID: ['4068123']；注入前 PID: ['4057536']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（4 条，详见 events.json）
- 15:53:37.443 [gcs/alive_flip] (True, '05e49cca008acd8fbfa18c15d8b7afd35c105e0930d52166f0df94cb') -> (False, None)
- 15:53:38.590 [sampler/pid_exit] ['4057536']
- 15:53:44.933 [sampler/pid_new] ['4068123']
- 15:53:45.446 [gcs/alive_flip] (False, None) -> (True, 'dae6a944cf20ee4fc6229aa443e2c9b38df0d0db06f133ca88683484')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | dae6a944 | 15:53:45.446 | 未判死（末 alive 15:57:37.493） | 232.047 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
