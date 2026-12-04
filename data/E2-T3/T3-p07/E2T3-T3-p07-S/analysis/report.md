# 轮次判读 E2T3-T3-p07-S（E2-T3/T3，S 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1796019963.062167（14:26:03.062，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 14:26:08.000 | 4.938 |
| t_proc | 14:26:11.452 | 8.390 |
| t_join | 14:26:17.257 | 14.196 |
| t_stable | 14:27:02.257 | 59.196 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: journal_baseline: 2026-11-30T14:26:08+08:00 shnu-dhlab009 systemd[1]: ray-worker-baseline.service: Scheduled restart job, restart counter is at 2.
- t_detect 交叉佐证（sampler lc 跳变）: 
- t_stable（稳定窗完成时刻）: 14:27:02.257；窗起点 14:26:17.257；窗内读数 45
- old_node_id: 33f8cf82aca36fb6f45a62c76a23072ecf78095302f22a351429b135
- new_node_id（稳定/末化身）: 530d17052ca394e7878f00da60ade97a49059f23b8894d3825b1d113；首个入池化身: 530d17052ca394e7878f00da60ade97a49059f23b8894d3825b1d113（t_join）
- 新 PID: ['3953023']；注入前 PID: ['3877875']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（3 条，详见 events.json）
- 14:26:04.049 [sampler/pid_exit] ['3877875']
- 14:26:11.452 [sampler/pid_new] ['3953023']
- 14:26:17.257 [gcs/alive_flip] (True, '33f8cf82aca36fb6f45a62c76a23072ecf78095302f22a351429b135') -> (True, '530d17052ca394e7878f00da60ade97a49059f23b8894d3825b1d113')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 530d1705 | 14:26:17.257 | 未判死（末 alive 14:30:02.298） | 225.041 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
