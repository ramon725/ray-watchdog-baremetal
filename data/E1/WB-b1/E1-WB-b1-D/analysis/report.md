# 轮次判读 E1-WB-b1-D（E1/D，W 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1795761663.243837（14:41:03.243，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 14:41:35.000 | 31.756 |
| t_proc | 14:41:04.209 | 0.965 |
| t_join | 14:41:04.536 | 1.293 |
| t_stable | 14:43:34.562 | 151.318 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: watchdog loop: [2026年 11月 27日 星期五 14:41:35 CST] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 14:41:35.913
- t_stable（稳定窗完成时刻）: 14:43:34.562；窗起点 14:42:49.562；窗内读数 45
- old_node_id: 2902e088c51c0648d1f06a9bce54daa7a9a10e4b087885aafbfcc4f3
- new_node_id（稳定/末化身）: 1558a4ec438156153fd8c9cdc73b239288d71f2ee6fbe0566d944c5a；首个入池化身: a454c5571ab980fdf595fa7753b091087e9afd725d38036a7e6c053d（t_join）
- 新 PID: ['140166']；注入前 PID: ['135856']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（33 条，详见 events.json）
- 14:41:03.537 [gcs/alive_flip] (True, '2902e088c51c0648d1f06a9bce54daa7a9a10e4b087885aafbfcc4f3') -> (False, '2902e088c51c0648d1f06a9bce54daa7a9a10e4b087885aafbfcc4f3')
- 14:41:04.209 [sampler/pid_exit] ['135856']
- 14:41:04.209 [sampler/pid_new] ['140166']
- 14:41:04.536 [gcs/alive_flip] (False, '2902e088c51c0648d1f06a9bce54daa7a9a10e4b087885aafbfcc4f3') -> (True, 'a454c5571ab980fdf595fa7753b091087e9afd725d38036a7e6c053d')
- 14:41:05.254 [sampler/ufw_block] +1 (cum 1)
- 14:41:06.301 [sampler/ufw_block] +1 (cum 2)
- 14:41:07.359 [sampler/ufw_block] +1 (cum 3)
- 14:41:08.417 [sampler/ufw_block] +1 (cum 4)
- 14:41:09.466 [sampler/ufw_block] +1 (cum 5)
- 14:41:10.514 [sampler/ufw_block] +1 (cum 6)
- 14:41:12.637 [sampler/ufw_block] +2 (cum 8)
- 14:41:13.701 [sampler/ufw_block] +1 (cum 9)
- 14:41:14.768 [sampler/ufw_block] +1 (cum 10)
- 14:41:25.352 [sampler/ufw_block] +1 (cum 11)
- 14:41:34.544 [gcs/alive_flip] (True, 'a454c5571ab980fdf595fa7753b091087e9afd725d38036a7e6c053d') -> (False, 'a454c5571ab980fdf595fa7753b091087e9afd725d38036a7e6c053d')
- 14:41:34.859 [sampler/pid_exit] ['140166']
- 14:41:35.000 [watchdog/loop] [2026年 11月 27日 星期五 14:41:35 CST] loop: raylet dead -> clean restart
- 14:41:39.063 [sampler/pid_new] ['140913']
- 14:41:39.544 [gcs/alive_flip] (False, 'a454c5571ab980fdf595fa7753b091087e9afd725d38036a7e6c053d') -> (True, '638591159818f49db08071e818193828a148b730485e34bebb32ee95')
- 14:41:45.368 [sampler/ufw_block] +1 (cum 12)
- 14:42:05.459 [sampler/ufw_block] +1 (cum 13)
- 14:42:09.552 [gcs/alive_flip] (True, '638591159818f49db08071e818193828a148b730485e34bebb32ee95') -> (False, '638591159818f49db08071e818193828a148b730485e34bebb32ee95')
- 14:42:09.683 [sampler/pid_exit] ['140913']
- 14:42:10.000 [watchdog/loop] [2026年 11月 27日 星期五 14:42:10 CST] loop: raylet dead -> clean restart
- 14:42:13.887 [sampler/pid_new] ['141660']
- 14:42:14.553 [gcs/alive_flip] (False, '638591159818f49db08071e818193828a148b730485e34bebb32ee95') -> (True, '241758ccd61a40ed23622e711ffbf1685f9d9e1b412d0bc9b4d4ee0f')
- 14:42:25.498 [sampler/ufw_block] +1 (cum 14)
- 14:42:43.491 [sampler/pid_exit] ['141660']
- 14:42:43.560 [gcs/alive_flip] (True, '241758ccd61a40ed23622e711ffbf1685f9d9e1b412d0bc9b4d4ee0f') -> (False, '241758ccd61a40ed23622e711ffbf1685f9d9e1b412d0bc9b4d4ee0f')
- 14:42:45.000 [watchdog/loop] [2026年 11月 27日 星期五 14:42:45 CST] loop: raylet dead -> clean restart
- 14:42:45.601 [sampler/ufw_block] +1 (cum 15)
- 14:42:48.764 [sampler/pid_new] ['142408']
- 14:42:49.562 [gcs/alive_flip] (False, '241758ccd61a40ed23622e711ffbf1685f9d9e1b412d0bc9b4d4ee0f') -> (True, '1558a4ec438156153fd8c9cdc73b239288d71f2ee6fbe0566d944c5a')

## 入池化身轨迹（逐循环编号，协议 §5；共 4 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | a454c557 | 14:41:04.536 | 14:41:34.544 | 29.007 | 否 |
| 2 | 63859115 | 14:41:39.544 | 14:42:09.552 | 29.007 | 否 |
| 3 | 241758cc | 14:42:14.553 | 14:42:43.560 | 28.007 | 否 |
| 4 | 1558a4ec | 14:42:49.562 | 未判死（末 alive 14:47:03.625） | 254.063 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 3 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | 0.0% | 0.0% | 42.2% |
| nodeid_continuity | 0.0% | 0.0% | 0.0% |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
