# 轮次判读 E1-WA-b1-D（E1/D，W 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1795764992.624698（15:36:32.624，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 15:37:04.000 | 31.375 |
| t_proc | 15:36:33.387 | 0.763 |
| t_join | 15:36:34.309 | 1.685 |
| t_stable | 15:39:04.334 | 151.709 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: watchdog loop: [Fri Nov 27 03:37:04 PM CST 2026] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 15:37:05.033
- t_stable（稳定窗完成时刻）: 15:39:04.334；窗起点 15:38:19.334；窗内读数 45
- old_node_id: 4aa8119c6b939c7f6ed444dcd0e7ca3210b56bfce3d339d7c73186c0
- new_node_id（稳定/末化身）: 5b5734c816b98ba0db29918857238426b45ef1a5d101349782590f2b；首个入池化身: 23161e9da3999e2267b6eca65673e8e635e433c12e9f01ba9d0bdf72（t_join）
- 新 PID: ['198135']；注入前 PID: ['193976']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（32 条，详见 events.json）
- 15:36:33.309 [gcs/alive_flip] (True, '4aa8119c6b939c7f6ed444dcd0e7ca3210b56bfce3d339d7c73186c0') -> (False, '4aa8119c6b939c7f6ed444dcd0e7ca3210b56bfce3d339d7c73186c0')
- 15:36:33.387 [sampler/pid_exit] ['193976']
- 15:36:33.387 [sampler/pid_new] ['198135']
- 15:36:34.309 [gcs/alive_flip] (False, '4aa8119c6b939c7f6ed444dcd0e7ca3210b56bfce3d339d7c73186c0') -> (True, '23161e9da3999e2267b6eca65673e8e635e433c12e9f01ba9d0bdf72')
- 15:36:34.443 [sampler/ufw_block] +1 (cum 31)
- 15:36:35.496 [sampler/ufw_block] +1 (cum 32)
- 15:36:36.555 [sampler/ufw_block] +1 (cum 33)
- 15:36:37.613 [sampler/ufw_block] +1 (cum 34)
- 15:36:38.671 [sampler/ufw_block] +1 (cum 35)
- 15:36:39.727 [sampler/ufw_block] +2 (cum 37)
- 15:36:40.789 [sampler/ufw_block] +1 (cum 38)
- 15:36:41.851 [sampler/ufw_block] +2 (cum 40)
- 15:36:55.584 [sampler/ufw_block] +1 (cum 41)
- 15:37:03.989 [sampler/pid_exit] ['198135']
- 15:37:04.000 [watchdog/loop] [Fri Nov 27 03:37:04 PM CST 2026] loop: raylet dead -> clean restart
- 15:37:04.316 [gcs/alive_flip] (True, '23161e9da3999e2267b6eca65673e8e635e433c12e9f01ba9d0bdf72') -> (False, '23161e9da3999e2267b6eca65673e8e635e433c12e9f01ba9d0bdf72')
- 15:37:09.213 [sampler/pid_new] ['200762']
- 15:37:09.316 [gcs/alive_flip] (False, '23161e9da3999e2267b6eca65673e8e635e433c12e9f01ba9d0bdf72') -> (True, '1aa023cfb2cf9fe0e3c3bcf925bb952b11d6ad4598171563432165c5')
- 15:37:15.536 [sampler/ufw_block] +1 (cum 42)
- 15:37:34.620 [sampler/ufw_block] +1 (cum 43)
- 15:37:38.864 [sampler/pid_exit] ['200762']
- 15:37:39.000 [watchdog/loop] [Fri Nov 27 03:37:39 PM CST 2026] loop: raylet dead -> clean restart
- 15:37:39.323 [gcs/alive_flip] (True, '1aa023cfb2cf9fe0e3c3bcf925bb952b11d6ad4598171563432165c5') -> (False, '1aa023cfb2cf9fe0e3c3bcf925bb952b11d6ad4598171563432165c5')
- 15:37:44.127 [sampler/pid_new] ['201524']
- 15:37:44.324 [gcs/alive_flip] (False, '1aa023cfb2cf9fe0e3c3bcf925bb952b11d6ad4598171563432165c5') -> (True, '35ab8dbbd44f687fcaeee3a766262cbd469ca8c89cd8da9a715dc291')
- 15:37:55.778 [sampler/ufw_block] +1 (cum 44)
- 15:38:13.805 [sampler/pid_exit] ['201524']
- 15:38:14.000 [watchdog/loop] [Fri Nov 27 03:38:14 PM CST 2026] loop: raylet dead -> clean restart
- 15:38:14.332 [gcs/alive_flip] (True, '35ab8dbbd44f687fcaeee3a766262cbd469ca8c89cd8da9a715dc291') -> (False, '35ab8dbbd44f687fcaeee3a766262cbd469ca8c89cd8da9a715dc291')
- 15:38:15.911 [sampler/ufw_block] +1 (cum 45)
- 15:38:19.075 [sampler/pid_new] ['202276']
- 15:38:19.334 [gcs/alive_flip] (False, '35ab8dbbd44f687fcaeee3a766262cbd469ca8c89cd8da9a715dc291') -> (True, '5b5734c816b98ba0db29918857238426b45ef1a5d101349782590f2b')

## 入池化身轨迹（逐循环编号，协议 §5；共 4 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 23161e9d | 15:36:34.309 | 15:37:04.316 | 29.005 | 否 |
| 2 | 1aa023cf | 15:37:09.316 | 15:37:39.323 | 29.007 | 否 |
| 3 | 35ab8dbb | 15:37:44.324 | 15:38:14.332 | 29.007 | 否 |
| 4 | 5b5734c8 | 15:38:19.334 | 未判死（末 alive 15:42:33.396） | 254.062 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 3 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | 0.0% | 0.0% | 42.2% |
| nodeid_continuity | 0.0% | 0.0% | 0.0% |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
