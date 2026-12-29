# DSV4.1 八卡训练优化的两轮实测

用户要求 16 个路由专家的裁剪网络在整图训练中，相对原始基线提升至少 10% 的整网 MFU，每小轮相对上一已接受版本提升至少 0.5%。

**截至第二轮，Intake 只接受了第一轮的参数预取优化。** 第二轮候选首次累计提升 10.155315%，独立复测提升 9.922190%。Reviewer 还复现了动态图复用回归。两轮的 `decision.json` 均为 `completed=false`。

## 按调用查看原始输入和输出

从[用户原始任务](task.json)开始。下表按两轮流程列出共 10 次调用，点击文件名可直接查看原始 JSON。每个文件都与运行归档逐字节一致。

| 阶段 | 角色 | 调用编号 | 输入 | 输出 |
| --- | --- | --- | --- | --- |
| 首轮分析 | Intake | `001-analyze-bcc13dde90` | [request.json](runs/rsi-woo2onbk/controller/logs/001-analyze-bcc13dde90/request.json) | [001-analyze-bcc13dde90.json](runs/rsi-woo2onbk/agents/intake/outbox/001-analyze-bcc13dde90.json) |
| 首轮开发 | Developer | `001-develop-3d1a1029b2` | [requirements.json](runs/rsi-woo2onbk/blockers/round-001/attempt-001/requirements.json) | [development.json](runs/rsi-woo2onbk/blockers/round-001/attempt-001/development.json) |
| 阻塞裁决 | Intake | `001-triage-4893353669` | [request.json](runs/rsi-woo2onbk/controller/logs/001-triage-4893353669/request.json) | [triage.json](runs/rsi-woo2onbk/blockers/round-001/attempt-001/triage.json) |
| 首轮继续开发 | Developer | `001-develop-f4246f0db4` | [requirements.json](runs/rsi-woo2onbk/deliveries/round-001/requirements.json) | [development.json](runs/rsi-woo2onbk/deliveries/round-001/development.json) |
| 首轮检视 | Reviewer | `001-review-a0a4d1260a` | [request.json](runs/rsi-woo2onbk/controller/logs/001-review-a0a4d1260a/request.json) | [review.json](runs/rsi-woo2onbk/deliveries/round-001/review.json) |
| 首轮裁决 | Intake | `001-decide-49287455c4` | [request.json](runs/rsi-woo2onbk/controller/logs/001-decide-49287455c4/request.json) | [decision.json](runs/rsi-woo2onbk/deliveries/round-001/decision.json) |
| 第二轮开发 | Developer | `002-develop-b5111594bc` | [requirements.json](runs/rsi-woo2onbk/deliveries/round-002/requirements.json) | [002-develop-b5111594bc.json](runs/rsi-woo2onbk/agents/developer/outbox/002-develop-b5111594bc.json) |
| 第二轮补充复核 | Developer | `002-develop-4b953fdb91` | [requirements.json](runs/rsi-woo2onbk/deliveries/round-002/requirements.json) | [development.json](runs/rsi-woo2onbk/deliveries/round-002/development.json) |
| 第二轮检视 | Reviewer | `002-review-daaa29a6a7` | [request.json](runs/rsi-woo2onbk/controller/logs/002-review-daaa29a6a7/request.json) | [review.json](runs/rsi-woo2onbk/deliveries/round-002/review.json) |
| 第二轮裁决 | Intake | `002-decide-74116684ca` | [request.json](runs/rsi-woo2onbk/controller/logs/002-decide-74116684ca/request.json) | [decision.json](runs/rsi-woo2onbk/deliveries/round-002/decision.json) |

Developer 的 `request.json` 与对应的 `requirements.json` 内容相同，表中链接到后者。第二轮两次开发使用同一份输入，两份不同的答复均保留。输出优先链接到 `blockers/` 和 `deliveries/` 中的归档，首次需求分析和第二轮另一次开发答复保留在各自的 `outbox/`。

原始 JSON 内的文件引用以当时的角色工作目录为准。案例只收录上述输入、输出及下方两份测量结果，未复制角色会话、逐卡日志、训练资产或项目快照，无法直接用 `--resume` 恢复运行。

## 三个角色做了什么

| 环节 | 第一轮 | 第二轮 |
| --- | --- | --- |
| Intake 制定条件 | 要求从慢卡时间线中扣除重叠区间，估算预取能节省多少时间 | 指定需要核实的 FX 节点，区分重复收集、类型转换和通信等待 |
| Developer 实测 | 梯度提前归约收益不足，1 GiB 预取出现梯度差异，最终选择 0.25 GiB 预取 | 跨分块复用 FP32 键表。Prof 中目标算子独占时间的中位数从 177.119 ms 降至 11.437 ms |
| Reviewer 独立复现 | 1 条 P3。配方测试未能发现专家数、预取和有效位掩码回退 | 2 条 P2。压缩键数在 252 与 256 之间变化时图复用失败，另有两项测试在独立安装环境中找不到配方 |
| Intake 裁决 | 接受预取，采纳检视意见，要求补充回归测试 | 采纳两条意见，判定 `DSV41-011` 未通过。保留首轮版本，要求修复后重新测量 |

第一轮曾有多次作业被 `SIGKILL` 终止。已完成的前两对性能测量中，一对为负，暂测中位数为 +0.558126%。Intake 要求继续同一轮，补齐原计划和追加配对。最终统计保留了这对负收益样本。

## 如何核对相对 MFU

启动时记录的 HyperParallel `upstream/master` 为 `d216e895103c06d8a49470dd3e02e6dd207529ec`。开发使用 8 张 Ascend910_9362，4 层、宽度 5120、序列长 4096、Top-6、BF16、全量重计算、FSDP 4、TP 2、SP 和 EP 2。基线 B0 与候选都使用原生 mHC 后端并固定输出有效位掩码。两项共同适配不计入优化收益。

| 轮次与组别 | 参照 A | 候选 C | 性能对数 | AA 噪声 | 相对 MFU 提升 |
| --- | --- | --- | ---: | ---: | ---: |
| 1 · increment | B0 | 预取版 P | 6 | 0.432464% | 1.071565% |
| 2 · increment | P | 预取与键表优化 | 3 | 0.237805% | 8.551472% |
| 2 · cumulative | B0 | 同一候选 | 3 | 0.310866% | 10.155315% |
| 2 · confirmation | B0 | 同一候选，独立复测 | 3 | 0.601212% | 9.922190% |

[首轮 verdict.json](runs/rsi-woo2onbk/deliveries/round-001/evidence/verdict.json) 和[第二轮 series.json](runs/rsi-woo2onbk/deliveries/round-002/evidence/series.json) 共记录 23 对测量，包含 8 对同版本噪声测量和 15 对性能比较。每次正式作业关闭 Prof，训练 30 步。第 11 至 30 步逐步取八卡最慢耗时，再对 20 步求平均。各窗口有效监督量相同，均为 653,279 个 token。

1. 首轮读取顶层 `pairs`。第二轮按 `comparisons` 下的 `increment`、`cumulative` 和 `confirmation` 分组，分别读取各自的 `pairs`。每对的 `order` 表示执行顺序。
2. 首轮使用原始记录中的 `ratio`。第二轮还可用 `ref_s / other_s - 1` 复算 `ratio`，两列步时的单位均为秒。每组取两对 AA 的最大绝对偏差作为噪声，合并 AC 和 CA 取中位数，乘 100 转成百分数。小轮还要求两种顺序的中位数均为正，合并收益严格超过噪声且至少为 0.5%。
3. 总目标直接对照 B0，并用独立一组测量确认。两轮增量不能相加。这里报告的是固定工作量下的相对 MFU 变化，未估算绝对 MFU。

第二轮正式计时中，P 和候选的单卡峰值已分配显存均为 17,573,078,016 字节。精度检查覆盖 30 步训练指标，分支梯度、参数更新和优化器状态只抽查了前 4 步。

这些数据可复算表中汇总值，无法单独验证设备全程独占或逐卡精度。完整训练资产、逐卡轨迹、候选源码和验收环境未随示例分发。
