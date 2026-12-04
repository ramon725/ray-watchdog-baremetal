# 轮次判读 E1-WB-b1-B（E1/B，W 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1795761430.448447（14:37:10.448，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect |  |  |
| t_proc | 14:37:11.380 | 0.932 |
| t_join | 14:37:12.483 | 2.035 |
| t_stable | 14:37:57.483 | 47.035 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: 无
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 14:37:57.483；窗起点 14:37:12.483；窗内读数 45
- old_node_id: 167dc06299fc52735f9832bcd43099a95777de5cdb177978a18304f4
- new_node_id（稳定/末化身）: 2902e088c51c0648d1f06a9bce54daa7a9a10e4b087885aafbfcc4f3；首个入池化身: 2902e088c51c0648d1f06a9bce54daa7a9a10e4b087885aafbfcc4f3（t_join）
- 新 PID: ['135856']；注入前 PID: ['4137187']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（4 条，详见 events.json）
- 14:37:10.482 [gcs/alive_flip] (True, '167dc06299fc52735f9832bcd43099a95777de5cdb177978a18304f4') -> (False, '167dc06299fc52735f9832bcd43099a95777de5cdb177978a18304f4')
- 14:37:11.380 [sampler/pid_exit] ['4137187']
- 14:37:11.380 [sampler/pid_new] ['135856']
- 14:37:12.483 [gcs/alive_flip] (False, '167dc06299fc52735f9832bcd43099a95777de5cdb177978a18304f4') -> (True, '2902e088c51c0648d1f06a9bce54daa7a9a10e4b087885aafbfcc4f3')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 2902e088 | 14:37:12.483 | 未判死（末 alive 14:39:09.510） | 117.028 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
