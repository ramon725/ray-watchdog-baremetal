# 轮次判读 E2HD-HD-p05-S（E2-head/HEAD，S 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796029338.996204（17:02:18.996，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect |  |  |
| t_proc | 17:02:26.663 | 7.667 |
| t_join | 17:02:26.401 | 7.405 |
| t_stable | 17:03:11.401 | 52.405 |
| t_head_down | 17:02:13.151 | -5.844 |
| t_head_ready | 17:02:18.397 | -0.599 |

- t_detect 来源: 无
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 17:03:11.401；窗起点 17:02:26.401；窗内读数 45
- old_node_id: 2b3a0ef342cc118215c00f89419327d3ea5a0ba2e1533f6a8676312a
- new_node_id（稳定/末化身）: ed94f443b2a9902ac540456f7f0cf03b3ccae6c14553f8d169fe3cb5；首个入池化身: ed94f443b2a9902ac540456f7f0cf03b3ccae6c14553f8d169fe3cb5（t_join）
- 新 PID: ['4105504']；注入前 PID: ['4095021']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（4 条，详见 events.json）
- 17:02:18.397 [gcs/alive_flip] (True, '2b3a0ef342cc118215c00f89419327d3ea5a0ba2e1533f6a8676312a') -> (False, None)
- 17:02:19.258 [sampler/pid_exit] ['4095021']
- 17:02:26.401 [gcs/alive_flip] (False, None) -> (True, 'ed94f443b2a9902ac540456f7f0cf03b3ccae6c14553f8d169fe3cb5')
- 17:02:26.663 [sampler/pid_new] ['4105504']

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | ed94f443 | 17:02:26.401 | 未判死（末 alive 17:06:18.452） | 232.051 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
