# 轮次判读 E1-WB-b2-D（E1/D，W 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1795769819.275222（16:56:59.275，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 16:57:31.000 | 31.725 |
| t_proc | 16:57:00.731 | 1.456 |
| t_join | 16:57:01.410 | 2.135 |
| t_stable | 16:59:30.429 | 151.154 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: watchdog loop: [2026年 11月 27日 星期五 16:57:31 CST] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 16:57:31.414
- t_stable（稳定窗完成时刻）: 16:59:30.429；窗起点 16:58:45.429；窗内读数 45
- old_node_id: 5901f79991553c8895d64e91af0e80c3721a6648a056fb70dc86d51d
- new_node_id（稳定/末化身）: ab8e4db5adb6e3f4a219c15c49173692c101ccce74237dcc1f1beba0；首个入池化身: a9b6c0ab8536609377908c43584367e4ed335a06bba12142b5736c56（t_join）
- 新 PID: ['267239']；注入前 PID: ['263124']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（32 条，详见 events.json）
- 16:56:59.408 [gcs/alive_flip] (True, '5901f79991553c8895d64e91af0e80c3721a6648a056fb70dc86d51d') -> (False, '5901f79991553c8895d64e91af0e80c3721a6648a056fb70dc86d51d')
- 16:56:59.664 [sampler/pid_exit] ['263124']
- 16:57:00.731 [sampler/pid_new] ['267239']
- 16:57:01.410 [gcs/alive_flip] (False, '5901f79991553c8895d64e91af0e80c3721a6648a056fb70dc86d51d') -> (True, 'a9b6c0ab8536609377908c43584367e4ed335a06bba12142b5736c56')
- 16:57:01.791 [sampler/ufw_block] +1 (cum 31)
- 16:57:02.848 [sampler/ufw_block] +1 (cum 32)
- 16:57:03.911 [sampler/ufw_block] +1 (cum 33)
- 16:57:04.970 [sampler/ufw_block] +1 (cum 34)
- 16:57:06.026 [sampler/ufw_block] +1 (cum 35)
- 16:57:07.091 [sampler/ufw_block] +2 (cum 37)
- 16:57:08.150 [sampler/ufw_block] +1 (cum 38)
- 16:57:09.209 [sampler/ufw_block] +2 (cum 40)
- 16:57:21.906 [sampler/ufw_block] +1 (cum 41)
- 16:57:30.413 [gcs/alive_flip] (True, 'a9b6c0ab8536609377908c43584367e4ed335a06bba12142b5736c56') -> (False, 'a9b6c0ab8536609377908c43584367e4ed335a06bba12142b5736c56')
- 16:57:31.000 [watchdog/loop] [2026年 11月 27日 星期五 16:57:31 CST] loop: raylet dead -> clean restart
- 16:57:31.414 [sampler/pid_exit] ['267239']
- 16:57:35.416 [gcs/alive_flip] (False, 'a9b6c0ab8536609377908c43584367e4ed335a06bba12142b5736c56') -> (True, '109a4d42288fb11cb629f6e3b06d0a30ef43af0a3dad8d3760714082')
- 16:57:35.606 [sampler/pid_new] ['267992']
- 16:57:43.017 [sampler/ufw_block] +1 (cum 42)
- 16:58:03.177 [sampler/ufw_block] +1 (cum 43)
- 16:58:05.278 [sampler/pid_exit] ['267992']
- 16:58:05.422 [gcs/alive_flip] (True, '109a4d42288fb11cb629f6e3b06d0a30ef43af0a3dad8d3760714082') -> (False, '109a4d42288fb11cb629f6e3b06d0a30ef43af0a3dad8d3760714082')
- 16:58:06.000 [watchdog/loop] [2026年 11月 27日 星期五 16:58:06 CST] loop: raylet dead -> clean restart
- 16:58:10.420 [gcs/alive_flip] (False, '109a4d42288fb11cb629f6e3b06d0a30ef43af0a3dad8d3760714082') -> (True, '0fba35e598a8e3fc86bbd3992a586f71437207a64abb1f03819b1395')
- 16:58:10.531 [sampler/pid_new] ['268740']
- 16:58:22.207 [sampler/ufw_block] +1 (cum 44)
- 16:58:40.197 [sampler/pid_exit] ['268740']
- 16:58:40.425 [gcs/alive_flip] (True, '0fba35e598a8e3fc86bbd3992a586f71437207a64abb1f03819b1395') -> (False, '0fba35e598a8e3fc86bbd3992a586f71437207a64abb1f03819b1395')
- 16:58:41.000 [watchdog/loop] [2026年 11月 27日 星期五 16:58:41 CST] loop: raylet dead -> clean restart
- 16:58:42.296 [sampler/ufw_block] +1 (cum 45)
- 16:58:45.429 [gcs/alive_flip] (False, '0fba35e598a8e3fc86bbd3992a586f71437207a64abb1f03819b1395') -> (True, 'ab8e4db5adb6e3f4a219c15c49173692c101ccce74237dcc1f1beba0')
- 16:58:45.468 [sampler/pid_new] ['269486']

## 入池化身轨迹（逐循环编号，协议 §5；共 4 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | a9b6c0ab | 16:57:01.410 | 16:57:30.413 | 28.004 | 否 |
| 2 | 109a4d42 | 16:57:35.416 | 16:58:05.422 | 29.003 | 否 |
| 3 | 0fba35e5 | 16:58:10.420 | 16:58:40.425 | 29.008 | 否 |
| 4 | ab8e4db5 | 16:58:45.429 | 未判死（末 alive 17:02:59.469） | 254.040 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 3 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | 0.0% | 0.0% | 42.2% |
| nodeid_continuity | 0.0% | 0.0% | 0.0% |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
