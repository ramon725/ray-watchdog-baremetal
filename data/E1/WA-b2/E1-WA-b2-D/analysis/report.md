# 轮次判读 E1-WA-b2-D（E1/D，W 组，192.168.2.20）

- 结局: **SUCCESS_STABLE**
- t0 = 1795763886.282948（15:18:06.282，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 15:18:38.000 | 31.717 |
| t_proc | 15:18:07.009 | 0.727 |
| t_join | 15:18:08.069 | 1.787 |
| t_stable | 15:20:38.094 | 151.812 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: watchdog loop: [Fri Nov 27 03:18:38 PM CST 2026] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 15:18:38.820
- t_stable（稳定窗完成时刻）: 15:20:38.094；窗起点 15:19:53.094；窗内读数 45
- old_node_id: 13baaf98429cfc5627d825f70cfaa64378ef97f2c9e8b004e051c7f1
- new_node_id（稳定/末化身）: 00c7b336ac330f527c241d392ab1e9a4d2fe443f9c71eabc8f19e2bb；首个入池化身: 83f0c09c62d1f7b0e617ecd6a39862194d84a7239d10696b0e585d5a（t_join）
- 新 PID: ['179575']；注入前 PID: ['175449']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（30 条，详见 events.json）
- 15:18:07.009 [sampler/pid_exit] ['175449']
- 15:18:07.009 [sampler/pid_new] ['179575']
- 15:18:07.069 [gcs/alive_flip] (True, '13baaf98429cfc5627d825f70cfaa64378ef97f2c9e8b004e051c7f1') -> (False, '13baaf98429cfc5627d825f70cfaa64378ef97f2c9e8b004e051c7f1')
- 15:18:08.069 [gcs/alive_flip] (False, '13baaf98429cfc5627d825f70cfaa64378ef97f2c9e8b004e051c7f1') -> (True, '83f0c09c62d1f7b0e617ecd6a39862194d84a7239d10696b0e585d5a')
- 15:18:09.131 [sampler/ufw_block] +1 (cum 16)
- 15:18:10.189 [sampler/ufw_block] +2 (cum 18)
- 15:18:11.250 [sampler/ufw_block] +2 (cum 20)
- 15:18:12.318 [sampler/ufw_block] +2 (cum 22)
- 15:18:13.379 [sampler/ufw_block] +2 (cum 24)
- 15:18:14.446 [sampler/ufw_block] +1 (cum 25)
- 15:18:29.286 [sampler/ufw_block] +1 (cum 26)
- 15:18:37.761 [sampler/pid_exit] ['179575']
- 15:18:38.000 [watchdog/loop] [Fri Nov 27 03:18:38 PM CST 2026] loop: raylet dead -> clean restart
- 15:18:38.077 [gcs/alive_flip] (True, '83f0c09c62d1f7b0e617ecd6a39862194d84a7239d10696b0e585d5a') -> (False, '83f0c09c62d1f7b0e617ecd6a39862194d84a7239d10696b0e585d5a')
- 15:18:41.992 [sampler/pid_new] ['180322']
- 15:18:43.077 [gcs/alive_flip] (False, '83f0c09c62d1f7b0e617ecd6a39862194d84a7239d10696b0e585d5a') -> (True, 'a739992f5c7e490a44a20f270445b13b4e1bcc3f94418c8671c93e69')
- 15:18:49.395 [sampler/ufw_block] +1 (cum 27)
- 15:19:10.598 [sampler/ufw_block] +1 (cum 28)
- 15:19:11.661 [sampler/pid_exit] ['180322']
- 15:19:12.084 [gcs/alive_flip] (True, 'a739992f5c7e490a44a20f270445b13b4e1bcc3f94418c8671c93e69') -> (False, 'a739992f5c7e490a44a20f270445b13b4e1bcc3f94418c8671c93e69')
- 15:19:13.000 [watchdog/loop] [Fri Nov 27 03:19:13 PM CST 2026] loop: raylet dead -> clean restart
- 15:19:16.949 [sampler/pid_new] ['181071']
- 15:19:18.086 [gcs/alive_flip] (False, 'a739992f5c7e490a44a20f270445b13b4e1bcc3f94418c8671c93e69') -> (True, '61466fae7eafc838579bb95d5bb907e19931b19ae7043ed24a96232a')
- 15:19:28.577 [sampler/ufw_block] +1 (cum 29)
- 15:19:46.612 [sampler/pid_exit] ['181071']
- 15:19:47.092 [gcs/alive_flip] (True, '61466fae7eafc838579bb95d5bb907e19931b19ae7043ed24a96232a') -> (False, '61466fae7eafc838579bb95d5bb907e19931b19ae7043ed24a96232a')
- 15:19:48.000 [watchdog/loop] [Fri Nov 27 03:19:48 PM CST 2026] loop: raylet dead -> clean restart
- 15:19:48.713 [sampler/ufw_block] +1 (cum 30)
- 15:19:51.871 [sampler/pid_new] ['181828']
- 15:19:53.094 [gcs/alive_flip] (False, '61466fae7eafc838579bb95d5bb907e19931b19ae7043ed24a96232a') -> (True, '00c7b336ac330f527c241d392ab1e9a4d2fe443f9c71eabc8f19e2bb')

## 入池化身轨迹（逐循环编号，协议 §5；共 4 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 83f0c09c | 15:18:08.069 | 15:18:38.077 | 29.007 | 否 |
| 2 | a739992f | 15:18:43.077 | 15:19:12.084 | 28.007 | 否 |
| 3 | 61466fae | 15:19:18.086 | 15:19:47.092 | 28.007 | 否 |
| 4 | 00c7b336 | 15:19:53.094 | 未判死（末 alive 15:24:07.157） | 254.062 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 3 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | 0.0% | 0.0% | 40.0% |
| nodeid_continuity | 0.0% | 0.0% | 0.0% |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
