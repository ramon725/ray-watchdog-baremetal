# 轮次判读 E2HD-HD-p01-W（E2-head/HEAD，W 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1796022127.722721（15:02:07.722，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 15:02:31.000 | 23.277 |
| t_proc | 15:02:35.815 | 28.093 |
| t_join | 15:02:35.958 | 28.236 |
| t_stable | 15:03:20.958 | 73.236 |
| t_head_down | 15:02:01.719 | -6.003 |
| t_head_ready | 15:02:06.949 | -0.773 |

- t_detect 来源: watchdog loop: [Mon Nov 30 03:02:31 PM CST 2026] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 15:02:31.598
- t_stable（稳定窗完成时刻）: 15:03:20.958；窗起点 15:02:35.958；窗内读数 45
- old_node_id: 58ded9a95101a9b96fb5b2635b754bc9bf832cdda095a429c64ea6e2
- new_node_id（稳定/末化身）: e99de54ac40e9dab12b58f5e73e9a39703b0c0b11a43c8dc2a315f04；首个入池化身: e99de54ac40e9dab12b58f5e73e9a39703b0c0b11a43c8dc2a315f04（t_join）
- 新 PID: ['4013572']；注入前 PID: ['3964908']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（5 条，详见 events.json）
- 15:02:06.949 [gcs/alive_flip] (True, '58ded9a95101a9b96fb5b2635b754bc9bf832cdda095a429c64ea6e2') -> (False, None)
- 15:02:26.319 [sampler/pid_exit] ['3964908']
- 15:02:31.000 [watchdog/loop] [Mon Nov 30 03:02:31 PM CST 2026] loop: raylet dead -> clean restart
- 15:02:35.815 [sampler/pid_new] ['4013572']
- 15:02:35.958 [gcs/alive_flip] (False, None) -> (True, 'e99de54ac40e9dab12b58f5e73e9a39703b0c0b11a43c8dc2a315f04')

## 入池化身轨迹（逐循环编号，协议 §5；共 1 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | e99de54a | 15:02:35.958 | 未判死（末 alive 15:06:07.005） | 211.047 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 0 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | — | — | — |
| nodeid_continuity | — | — | — |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
