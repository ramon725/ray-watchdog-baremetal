# 轮次判读 E1-WA-b3-D（E1/D，W 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1795766881.815800（16:08:01.815，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 16:08:33.000 | 31.184 |
| t_proc | 16:08:03.414 | 1.598 |
| t_join | 16:08:03.731 | 1.916 |
| t_stable | 16:10:32.755 | 150.940 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: watchdog loop: [Fri Nov 27 04:08:33 PM CST 2026] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 16:08:34.126
- t_stable（稳定窗完成时刻）: 16:10:32.755；窗起点 16:09:47.755；窗内读数 45
- old_node_id: 93df0fc63625a1c053ae61a256289112f55c2cd4c08d7331b64ea244
- new_node_id（稳定/末化身）: 70df009bd32e08becd3fdb0b4e647a3443066f5703595f92163b3902；首个入池化身: e5649f38c09eb54264a43c218740cfafc65408561970736eb17c3e6f（t_join）
- 新 PID: ['232477']；注入前 PID: ['228338']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（33 条，详见 events.json）
- 16:08:02.346 [sampler/pid_exit] ['228338']
- 16:08:02.730 [gcs/alive_flip] (True, '93df0fc63625a1c053ae61a256289112f55c2cd4c08d7331b64ea244') -> (False, '93df0fc63625a1c053ae61a256289112f55c2cd4c08d7331b64ea244')
- 16:08:03.414 [sampler/ufw_block] +1 (cum 46)
- 16:08:03.414 [sampler/pid_new] ['232477']
- 16:08:03.731 [gcs/alive_flip] (False, '93df0fc63625a1c053ae61a256289112f55c2cd4c08d7331b64ea244') -> (True, 'e5649f38c09eb54264a43c218740cfafc65408561970736eb17c3e6f')
- 16:08:04.473 [sampler/ufw_block] +1 (cum 47)
- 16:08:05.536 [sampler/ufw_block] +1 (cum 48)
- 16:08:06.601 [sampler/ufw_block] +1 (cum 49)
- 16:08:07.663 [sampler/ufw_block] +1 (cum 50)
- 16:08:08.732 [sampler/ufw_block] +1 (cum 51)
- 16:08:09.794 [sampler/ufw_block] +1 (cum 52)
- 16:08:10.851 [sampler/ufw_block] +2 (cum 54)
- 16:08:11.909 [sampler/ufw_block] +1 (cum 55)
- 16:08:24.586 [sampler/ufw_block] +1 (cum 56)
- 16:08:32.736 [gcs/alive_flip] (True, 'e5649f38c09eb54264a43c218740cfafc65408561970736eb17c3e6f') -> (False, 'e5649f38c09eb54264a43c218740cfafc65408561970736eb17c3e6f')
- 16:08:33.000 [watchdog/loop] [Fri Nov 27 04:08:33 PM CST 2026] loop: raylet dead -> clean restart
- 16:08:33.075 [sampler/pid_exit] ['232477']
- 16:08:38.349 [sampler/pid_new] ['233224']
- 16:08:38.739 [gcs/alive_flip] (False, 'e5649f38c09eb54264a43c218740cfafc65408561970736eb17c3e6f') -> (True, '122720c4d5ec47fe02bcd3785dabfbbc65edfb0d633c7d82aa7e69e2')
- 16:08:43.646 [sampler/ufw_block] +1 (cum 57)
- 16:09:03.779 [sampler/ufw_block] +1 (cum 58)
- 16:09:07.746 [gcs/alive_flip] (True, '122720c4d5ec47fe02bcd3785dabfbbc65edfb0d633c7d82aa7e69e2') -> (False, '122720c4d5ec47fe02bcd3785dabfbbc65edfb0d633c7d82aa7e69e2')
- 16:09:08.000 [watchdog/loop] [Fri Nov 27 04:09:08 PM CST 2026] loop: raylet dead -> clean restart
- 16:09:08.010 [sampler/pid_exit] ['233224']
- 16:09:13.273 [sampler/pid_new] ['233973']
- 16:09:13.746 [gcs/alive_flip] (False, '122720c4d5ec47fe02bcd3785dabfbbc65edfb0d633c7d82aa7e69e2') -> (True, '9386c49fea8dbdc5fb93d9753feda6627e6ceaa444a45a712937c952')
- 16:09:24.954 [sampler/ufw_block] +1 (cum 59)
- 16:09:42.753 [gcs/alive_flip] (True, '9386c49fea8dbdc5fb93d9753feda6627e6ceaa444a45a712937c952') -> (False, '9386c49fea8dbdc5fb93d9753feda6627e6ceaa444a45a712937c952')
- 16:09:42.997 [sampler/pid_exit] ['233973']
- 16:09:43.000 [watchdog/loop] [Fri Nov 27 04:09:43 PM CST 2026] loop: raylet dead -> clean restart
- 16:09:45.118 [sampler/ufw_block] +1 (cum 60)
- 16:09:47.755 [gcs/alive_flip] (False, '9386c49fea8dbdc5fb93d9753feda6627e6ceaa444a45a712937c952') -> (True, '70df009bd32e08becd3fdb0b4e647a3443066f5703595f92163b3902')
- 16:09:48.288 [sampler/pid_new] ['234719']

## 入池化身轨迹（逐循环编号，协议 §5；共 4 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | e5649f38 | 16:08:03.731 | 16:08:32.736 | 28.006 | 否 |
| 2 | 122720c4 | 16:08:38.739 | 16:09:07.746 | 28.008 | 否 |
| 3 | 9386c49f | 16:09:13.746 | 16:09:42.753 | 28.007 | 否 |
| 4 | 70df009b | 16:09:47.755 | 未判死（末 alive 16:14:02.815） | 255.060 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 3 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | 0.0% | 0.0% | 40.0% |
| nodeid_continuity | 0.0% | 0.0% | 0.0% |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
