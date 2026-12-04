# 轮次判读 E2T3-T3-p08-S（E2-T3/T3，S 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796014897.540683（13:01:37.540，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 13:01:42.000 | 4.459 |
| t_proc | 13:01:44.855 | 7.315 |
| t_join | 13:01:51.092 | 13.552 |
| t_stable | 13:02:36.092 | 58.552 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: journal_baseline: 2026-11-30T13:01:42+08:00 shnu-dhlab009 systemd[1]: ray-worker-baseline.service: Scheduled restart job, restart counter is at 1.
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 13:02:36.092；窗起点 13:01:51.092；窗内读数 45
- old_node_id: 51f911d1774a421b9694bdc793090fc07b1062b1325b6b289e951330
- new_node_id（稳定/末化身）: 33f8cf82aca36fb6f45a62c76a23072ecf78095302f22a351429b135；首个入池化身: 33f8cf82aca36fb6f45a62c76a23072ecf78095302f22a351429b135（t_join）
- 新 PID: ['3877875']；注入前 PID: ['3867566']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（3 条，详见 events.json）
- 13:01:38.524 [sampler/pid_exit] ['3867566']
- 13:01:44.855 [sampler/pid_new] ['3877875']
- 13:01:51.092 [gcs/alive_flip] (True, '51f911d1774a421b9694bdc793090fc07b1062b1325b6b289e951330') -> (True, '33f8cf82aca36fb6f45a62c76a23072ecf78095302f22a351429b135')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 33f8cf82 | 13:01:51.092 | 未判死（末 alive 13:05:37.146） | 226.054 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
