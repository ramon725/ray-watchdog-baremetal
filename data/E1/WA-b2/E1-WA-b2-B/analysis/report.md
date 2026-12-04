# 轮次判读 E1-WA-b2-B（E1/B，W 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1795763653.441274（15:14:13.441，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect |  |  |
| t_proc | 15:14:14.763 | 1.323 |
| t_join | 15:14:15.017 | 1.576 |
| t_stable | 15:15:00.017 | 46.576 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: 无
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 15:15:00.017；窗起点 15:14:15.017；窗内读数 45
- old_node_id: b39a742e5c0809ce96a73f8ddeb6d653233f9b3cce1bf556b71fd34a
- new_node_id（稳定/末化身）: 13baaf98429cfc5627d825f70cfaa64378ef97f2c9e8b004e051c7f1；首个入池化身: 13baaf98429cfc5627d825f70cfaa64378ef97f2c9e8b004e051c7f1（t_join）
- 新 PID: ['175449']；注入前 PID: ['4142977']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（4 条，详见 events.json）
- 15:14:13.709 [sampler/pid_exit] ['4142977']
- 15:14:14.016 [gcs/alive_flip] (True, 'b39a742e5c0809ce96a73f8ddeb6d653233f9b3cce1bf556b71fd34a') -> (False, 'b39a742e5c0809ce96a73f8ddeb6d653233f9b3cce1bf556b71fd34a')
- 15:14:14.763 [sampler/pid_new] ['175449']
- 15:14:15.017 [gcs/alive_flip] (False, 'b39a742e5c0809ce96a73f8ddeb6d653233f9b3cce1bf556b71fd34a') -> (True, '13baaf98429cfc5627d825f70cfaa64378ef97f2c9e8b004e051c7f1')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 13baaf98 | 15:14:15.017 | 未判死（末 alive 15:16:13.043） | 118.026 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
