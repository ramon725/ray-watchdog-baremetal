# 轮次判读 E2T3-T3-p06-W（E2-T3/T3，W 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796009693.142452（11:34:53.142，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 11:35:04.000 | 10.858 |
| t_proc | 11:35:07.941 | 14.799 |
| t_join | 11:35:08.891 | 15.749 |
| t_stable | 11:35:53.891 | 60.749 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: watchdog loop: [2026年 11月 30日 星期一 11:35:04 CST] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 11:35:04.778
- t_stable（稳定窗完成时刻）: 11:35:53.891；窗起点 11:35:08.891；窗内读数 45
- old_node_id: 2c9af7720fcd7de5fa58265883c90aeabddd309fa838a6e39724125b
- new_node_id（稳定/末化身）: 84c59b15348868bb44615557d9e8e796229f009d943c7dbacf9925b7；首个入池化身: 84c59b15348868bb44615557d9e8e796229f009d943c7dbacf9925b7（t_join）
- 新 PID: ['3791449']；注入前 PID: ['3775716']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（5 条，详见 events.json）
- 11:34:54.190 [sampler/pid_exit] ['3775716']
- 11:35:04.000 [watchdog/loop] [2026年 11月 30日 星期一 11:35:04 CST] loop: raylet dead -> clean restart
- 11:35:07.890 [gcs/alive_flip] (True, '2c9af7720fcd7de5fa58265883c90aeabddd309fa838a6e39724125b') -> (False, '2c9af7720fcd7de5fa58265883c90aeabddd309fa838a6e39724125b')
- 11:35:07.941 [sampler/pid_new] ['3791449']
- 11:35:08.891 [gcs/alive_flip] (False, '2c9af7720fcd7de5fa58265883c90aeabddd309fa838a6e39724125b') -> (True, '84c59b15348868bb44615557d9e8e796229f009d943c7dbacf9925b7')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 84c59b15 | 11:35:08.891 | 未判死（末 alive 11:38:52.947） | 224.056 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
