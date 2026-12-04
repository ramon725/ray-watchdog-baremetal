# 轮次判读 E2HD-HD-p02-W（E2-head/HEAD，W 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1796024186.969471（15:36:26.969，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 15:36:40.000 | 13.031 |
| t_proc | 15:36:44.504 | 17.535 |
| t_join | 15:36:44.959 | 17.990 |
| t_stable | 15:37:29.959 | 62.990 |
| t_head_down | 15:36:20.698 | -6.271 |
| t_head_ready | 15:36:26.952 | -0.017 |

- t_detect 来源: watchdog loop: [Mon Nov 30 03:36:40 PM CST 2026] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 15:36:40.294
- t_stable（稳定窗完成时刻）: 15:37:29.959；窗起点 15:36:44.959；窗内读数 45
- old_node_id: 787cad947e0e19ba5b9e1ee15ac05ddda9c7cfa6aa9c42093a6051b9
- new_node_id（稳定/末化身）: 453953ec487b24768ce8c7bcd482ef9801f8c298a0aefa6942870046；首个入池化身: 453953ec487b24768ce8c7bcd482ef9801f8c298a0aefa6942870046（t_join）
- 新 PID: ['4049648']；注入前 PID: ['4039004']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（5 条，详见 events.json）
- 15:36:26.952 [gcs/alive_flip] (True, '787cad947e0e19ba5b9e1ee15ac05ddda9c7cfa6aa9c42093a6051b9') -> (False, None)
- 15:36:27.562 [sampler/pid_exit] ['4039004']
- 15:36:40.000 [watchdog/loop] [Mon Nov 30 03:36:40 PM CST 2026] loop: raylet dead -> clean restart
- 15:36:44.504 [sampler/pid_new] ['4049648']
- 15:36:44.959 [gcs/alive_flip] (False, None) -> (True, '453953ec487b24768ce8c7bcd482ef9801f8c298a0aefa6942870046')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 453953ec | 15:36:44.959 | 未判死（末 alive 15:40:27.009） | 222.050 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
