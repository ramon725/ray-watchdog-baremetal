# 轮次判读 E1-WB-b3-D（E1/D，W 组，192.168.2.19）

- 结局: **SUCCESS_STABLE**
- t0 = 1795768172.191081（16:29:32.191，来源 inject_ack_remote）
- 判据: 180 s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）

## 时间口径（相对 t0，秒；空=未观测到）

| 字段 | 绝对时刻(CST) | Δt0 (s) |
|---|---|---|
| t_detect | 16:30:04.000 | 31.809 |
| t_proc | 16:29:32.975 | 0.785 |
| t_join | 16:29:34.042 | 1.851 |
| t_stable | 16:32:03.066 | 150.875 |
| t_head_down |  |  |
| t_head_ready |  |  |

- t_detect 来源: watchdog loop: [2026年 11月 27日 星期五 16:30:04 CST] loop: raylet dead -> clean restart
- t_detect 交叉佐证（sampler lc 跳变）: 16:30:04.653
- t_stable（稳定窗完成时刻）: 16:32:03.066；窗起点 16:31:18.066；窗内读数 45
- old_node_id: 1558a4ec438156153fd8c9cdc73b239288d71f2ee6fbe0566d944c5a
- new_node_id（稳定/末化身）: fa114ede10ec74360827c3ec114541a0be1f869ce12636f9d9df4b0b；首个入池化身: 929d709eeadb5e7b7377e77d73895b5a18ee7e7daa4465ce72bab886（t_join）
- 新 PID: ['238536']；注入前 PID: ['142408']

## 流完整性
- worker 流断段: 0；gcs 流断段: 0

## 机制链事件（30 条，详见 events.json）
- 16:29:32.975 [sampler/pid_exit] ['142408']
- 16:29:32.975 [sampler/pid_new] ['238536']
- 16:29:33.041 [gcs/alive_flip] (True, '1558a4ec438156153fd8c9cdc73b239288d71f2ee6fbe0566d944c5a') -> (False, '1558a4ec438156153fd8c9cdc73b239288d71f2ee6fbe0566d944c5a')
- 16:29:34.021 [sampler/ufw_block] +1 (cum 16)
- 16:29:34.042 [gcs/alive_flip] (False, '1558a4ec438156153fd8c9cdc73b239288d71f2ee6fbe0566d944c5a') -> (True, '929d709eeadb5e7b7377e77d73895b5a18ee7e7daa4465ce72bab886')
- 16:29:35.071 [sampler/ufw_block] +2 (cum 18)
- 16:29:36.141 [sampler/ufw_block] +2 (cum 20)
- 16:29:37.199 [sampler/ufw_block] +2 (cum 22)
- 16:29:38.247 [sampler/ufw_block] +2 (cum 24)
- 16:29:39.299 [sampler/ufw_block] +1 (cum 25)
- 16:29:55.157 [sampler/ufw_block] +1 (cum 26)
- 16:30:03.048 [gcs/alive_flip] (True, '929d709eeadb5e7b7377e77d73895b5a18ee7e7daa4465ce72bab886') -> (False, '929d709eeadb5e7b7377e77d73895b5a18ee7e7daa4465ce72bab886')
- 16:30:03.595 [sampler/pid_exit] ['238536']
- 16:30:04.000 [watchdog/loop] [2026年 11月 27日 星期五 16:30:04 CST] loop: raylet dead -> clean restart
- 16:30:07.831 [sampler/pid_new] ['239292']
- 16:30:09.050 [gcs/alive_flip] (False, '929d709eeadb5e7b7377e77d73895b5a18ee7e7daa4465ce72bab886') -> (True, '6e316d30aa320cc39ef0aaf0e233b02bb16a2f0868eb749920e41161')
- 16:30:14.183 [sampler/ufw_block] +1 (cum 27)
- 16:30:34.271 [sampler/ufw_block] +1 (cum 28)
- 16:30:38.055 [gcs/alive_flip] (True, '6e316d30aa320cc39ef0aaf0e233b02bb16a2f0868eb749920e41161') -> (False, '6e316d30aa320cc39ef0aaf0e233b02bb16a2f0868eb749920e41161')
- 16:30:38.500 [sampler/pid_exit] ['239292']
- 16:30:39.000 [watchdog/loop] [2026年 11月 27日 星期五 16:30:39 CST] loop: raylet dead -> clean restart
- 16:30:42.753 [sampler/pid_new] ['240045']
- 16:30:44.058 [gcs/alive_flip] (False, '6e316d30aa320cc39ef0aaf0e233b02bb16a2f0868eb749920e41161') -> (True, '6ff39725c469216d1137f99878544d0f8df802d440e71a740141f72c')
- 16:30:55.455 [sampler/ufw_block] +1 (cum 29)
- 16:31:13.063 [gcs/alive_flip] (True, '6ff39725c469216d1137f99878544d0f8df802d440e71a740141f72c') -> (False, '6ff39725c469216d1137f99878544d0f8df802d440e71a740141f72c')
- 16:31:13.420 [sampler/pid_exit] ['240045']
- 16:31:14.000 [watchdog/loop] [2026年 11月 27日 星期五 16:31:14 CST] loop: raylet dead -> clean restart
- 16:31:15.520 [sampler/ufw_block] +1 (cum 30)
- 16:31:17.632 [sampler/pid_new] ['240795']
- 16:31:18.066 [gcs/alive_flip] (False, '6ff39725c469216d1137f99878544d0f8df802d440e71a740141f72c') -> (True, 'fa114ede10ec74360827c3ec114541a0be1f869ce12636f9d9df4b0b')

## 入池化身轨迹（逐循环编号，协议 §5；共 4 个化身）

| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |
|---|---|---|---|---|---|
| 1 | 929d709e | 16:29:34.042 | 16:30:03.048 | 28.006 | 否 |
| 2 | 6e316d30 | 16:30:09.050 | 16:30:38.055 | 28.006 | 否 |
| 3 | 6ff39725 | 16:30:44.058 | 16:31:13.063 | 28.007 | 否 |
| 4 | fa114ede | 16:31:18.066 | 未判死（末 alive 16:35:33.126） | 255.060 | 是 |

## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 3 个）

| 规则 | 1 s | 5 s | 15 s |
|---|---|---|
| online_only | 0.0% | 0.0% | 40.0% |
| nodeid_continuity | 0.0% | 0.0% | 0.0% |

> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。
