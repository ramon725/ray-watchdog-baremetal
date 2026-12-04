# 轮次判读 E2HD-HD-p08-S（E2-head/HEAD，S 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796048012.202490（22:13:32.202，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect |  |  |
| t_proc | 22:13:45.431 | 13.229 |
| t_join | 22:13:45.143 | 12.941 |
| t_stable | 22:14:30.143 | 57.941 |
| t_head_down | 22:13:25.889 | -6.313 |
| t_head_ready | 22:13:32.141 | -0.061 |

- t_detect 来源: 无
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 22:14:30.143；窗起点 22:13:45.143；窗内读数 45
- old_node_id: 96b653796ff2499bd7566dcd93efe787394be02176c2952be06bc573
- new_node_id（稳定/末化身）: 97b566d84c1f75a8a0d644593babed59b0f77d9ede900978ab7ab9d2；首个入池化身: 97b566d84c1f75a8a0d644593babed59b0f77d9ede900978ab7ab9d2（t_join）
- 新 PID: ['202738']；注入前 PID: ['186856']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（4 条，详见 events.json）
- 22:13:32.141 [gcs/alive_flip] (True, '96b653796ff2499bd7566dcd93efe787394be02176c2952be06bc573') -> (False, None)
- 22:13:38.037 [sampler/pid_exit] ['186856']
- 22:13:45.143 [gcs/alive_flip] (False, None) -> (True, '97b566d84c1f75a8a0d644593babed59b0f77d9ede900978ab7ab9d2')
- 22:13:45.431 [sampler/pid_new] ['202738']

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 97b566d8 | 22:13:45.143 | 未判死（末 alive 22:17:32.193） | 227.051 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
