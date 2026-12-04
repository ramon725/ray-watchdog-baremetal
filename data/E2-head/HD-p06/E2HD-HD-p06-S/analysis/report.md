# 轮次判读 E2HD-HD-p06-S（E2-head/HEAD，S 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796026248.009587（16:10:48.009，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect |  |  |
| t_proc | 16:10:56.409 | 8.400 |
| t_join | 16:10:56.939 | 8.930 |
| t_stable | 16:11:41.939 | 53.930 |
| t_head_down | 16:10:41.677 | -6.332 |
| t_head_ready | 16:10:47.935 | -0.074 |

- t_detect 来源: 无
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 16:11:41.939；窗起点 16:10:56.939；窗内读数 45
- old_node_id: fb57da95acc27a23a03d64ae170476b332f22737ec06bc3fcea5f3df
- new_node_id（稳定/末化身）: 832d4667635fb06d79df72f89e5bbf4bb1f537de8a1d5a5ee0fa1552；首个入池化身: 832d4667635fb06d79df72f89e5bbf4bb1f537de8a1d5a5ee0fa1552（t_join）
- 新 PID: ['4053158']；注入前 PID: ['4042770']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（4 条，详见 events.json）
- 16:10:47.935 [gcs/alive_flip] (True, 'fb57da95acc27a23a03d64ae170476b332f22737ec06bc3fcea5f3df') -> (False, None)
- 16:10:50.078 [sampler/pid_exit] ['4042770']
- 16:10:56.409 [sampler/pid_new] ['4053158']
- 16:10:56.939 [gcs/alive_flip] (False, None) -> (True, '832d4667635fb06d79df72f89e5bbf4bb1f537de8a1d5a5ee0fa1552')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 832d4667 | 16:10:56.939 | 未判死（末 alive 16:14:47.995） | 231.056 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
