# DSV4.1 八卡整图训练优化的九轮实测

[原始任务](task.json)要求 16 个路由专家的裁剪网络在整图训练中，相对原始基线提升至少 10% 的整网 MFU，每小轮相对上一已接受版本提升至少 0.5%。

**第 9 轮完成，Intake 确认 30 项要求和回归全部通过。** 第 8 轮 Cast 相对 B0 的整网 MFU 提升 11.918239%，独立八卡复测提升 **12.390935%**。第 9 轮只补充测试，核对训练代码、配方、工作量和计时入口后复算第 8 轮数据，未新增正式性能样本。可查看[最终裁决](runs/rsi-woo2onbk/deliveries/round-009/decision.json)、[版本核对](runs/rsi-woo2onbk/final/evidence/identity.json)和[最终验收汇总](runs/rsi-woo2onbk/final/evidence/delivery.json)。

## 每轮改了什么

Reviewer 共提出 13 条意见，其中 P2 有 8 条，P3 有 5 条。Intake 全部采纳。通过数来自各轮 `decision.json` 的 `acceptance_review.checks`。新发现的代码问题可能要求下一轮继续修改，即使当前阶段的检查已全部通过。

| 轮次 | Intake 验收通过数 | 检视意见 | 本轮工作与裁决 |
| --- | ---: | --- | --- |
| 1 | 9 / 9 | 1 条 P3 | 比较梯度归约和预取策略。接受 0.25 GiB 的 FSDP 参数预取版 P，要求补充配方回归测试。 |
| 2 | 10 / 11 | 2 条 P2 | 分块复用 FP32 键表。独立复测未达标，动态压缩键数使图复用失败，另有测试依赖源码目录。保留 P。 |
| 3 | 11 / 14 | 3 条 P2 | Stable 修复动态形状和配方路径。新增 RMSNorm 反向溢出、参考接口和资源估算问题，还需修正显存汇总。 |
| 4 | 14 / 19 | 2 条 P2、1 条 P3 | Safe 修复溢出和接口。继续修复估算后端契约、反向临时张量漏算及纯 CPU 测试兼容性。 |
| 5 | 18 / 23 | 1 条 P2、1 条 P3 | Census 修复估算问题。累计提升 9.9989199364%，按未舍入值判定未达标。还需修复动态补齐和 Pylint 问题。 |
| 6 | 25 / 26 | 1 条 P3 | Replay 修复动态图回放和 Pylint 问题。独立复测低于 10%，Lizard 增量检查仍未通过。 |
| 7 | 28 / 28 | 无 | Axis 降低动态序列处理函数的复杂度，回归通过。接受 Axis 为下一轮比较基线。 |
| 8 | 29 / 29 | 1 条 P3 | Cast 调整稀疏注意力中 BF16 转换和 sink 列切片的顺序。性能达标，要求补充能实际覆盖 NPU BF16 分支的测试。 |
| 9 | 30 / 30 | 无 | 补齐分支和反向梯度测试。152 项项目测试、4 项指定模型测试及 12 组 NPU 注意力对照通过，R8-01 关闭。 |

第一轮曾有多次作业被 `SIGKILL` 终止。已完成的前两对性能测量中，一对为负，暂测中位数为 +0.558126%。[Intake 裁决](runs/rsi-woo2onbk/blockers/round-001/attempt-001/triage.json)要求在同一轮补齐原计划和追加配对，最终统计保留了负收益样本。第二轮首次答复后，控制器在保存证据快照时中断，随后从同一运行目录恢复。两次开发答复均在下方列出。

## 如何核对相对 MFU

启动记录中的 HyperParallel `upstream/master` 为 `d216e895103c06d8a49470dd3e02e6dd207529ec`。角色收到的公开快照不含可独立核验的 Git 提交号，Intake 根据源码摘要核对版本。实验使用 8 张 Ascend910_9362，4 层、宽度 5120、序列长 4096、16 个路由专家、Top-6、BF16、全量重计算、FSDP 4、TP 2、SP 和 EP 2。B0 与候选都使用原生 mHC 后端并固定输出有效位掩码。两项共同适配不计入优化收益。

点击轮次查看原始配对记录。增量以表中列出的已接受版本为参照，累计与独立确认均直接对照原始基线 B0。各轮增量不能相加。第 1 轮的增量和累计来自同一组测量，表中横线表示没有独立确认批次。

| 轮次 | 候选 | 增量参照 | 相对增量 | 相对 B0 累计 | 独立确认 | 配对数（含 AA） |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| [1](runs/rsi-woo2onbk/deliveries/round-001/evidence/verdict.json) | 预取版 P | B0 | 1.071565% | 1.071565% | — | 8 |
| [2](runs/rsi-woo2onbk/deliveries/round-002/evidence/series.json) | 键表优化 | P | 8.551472% | 10.155315% | 9.922190% | 15 |
| [3](runs/rsi-woo2onbk/deliveries/round-003/evidence/series.json) | Stable | P | 8.831570% | 9.801040% | — | 10 |
| [4](runs/rsi-woo2onbk/deliveries/round-004/evidence/series.json) | Safe | P | 8.343622% | 9.669925% | — | 10 |
| [5](runs/rsi-woo2onbk/deliveries/round-005/evidence/series.json) | Census | P | 8.343594% | 9.998920% | — | 10 |
| [6](runs/rsi-woo2onbk/deliveries/round-006/evidence/series.json) | Replay | P | 8.790230% | 10.048117% | 9.867107% | 15 |
| [7](runs/rsi-woo2onbk/deliveries/round-007/evidence/series.json) | Axis | P | 8.597235% | 9.589340% | — | 10 |
| [8](runs/rsi-woo2onbk/deliveries/round-008/evidence/series.json) | Cast | Axis | 2.465644% | 11.918239% | 12.390935% | 15 |

8 轮正式计时共保留 93 对、186 次独立八卡作业，其中 36 对用于同版本噪声测量，57 对用于性能比较。每次正式计时关闭 Prof，训练 30 步。第 11 至 30 步逐步取八卡最慢耗时，再求 20 步的平均值。各窗口有效监督量均为 653,279 个 token。表中报告固定工作量下的相对 MFU 变化，未估算绝对 MFU。

1. 第 1 轮读取顶层 `pairs`。第 2 至 8 轮读取 `comparisons` 中各组的 `pairs`。`increment`、`cumulative`、`confirmation` 分别对应增量、累计和独立确认。
2. 每对的 `order` 记录执行顺序。AA 表示两次参照测量，AC 和 CA 表示参照与候选的两种执行顺序。第 1 轮使用归档的 `ratio`，其余各轮还可用 `ref_s / other_s - 1` 复算。
3. 每组取两对 AA 的最大绝对偏差作为噪声，合并 AC 和 CA 取中位数，乘 100 转成百分数。小轮要求两种顺序的中位数均为正，合并收益严格超过噪声且至少为 0.5%。第 4 轮累计比较的噪声达到 8.388343%，原记录保留了这组波动。
4. 最终独立确认的噪声为 0.353832%。第 9 轮的 `delivery.json` 在 `prior_ratios` 中保留了第 8 轮逐对复算结果。`identity.json` 中的 `only_changed` 只列出测试文件，`new_timing_jobs` 为空。

## 按调用查看原始输入和输出

共 31 次调用，Intake 和 Developer 各 11 次，Reviewer 9 次。点击文件名可查看原始 JSON。

| 轮次 | 角色与阶段 | 调用编号 | 输入 | 输出 |
| --- | --- | --- | --- | --- |
| 1 | Intake · 需求分析 | `001-analyze-bcc13dde90` | [request.json](runs/rsi-woo2onbk/controller/logs/001-analyze-bcc13dde90/request.json) | [001-analyze-bcc13dde90.json](runs/rsi-woo2onbk/agents/intake/outbox/001-analyze-bcc13dde90.json) |
| 1 | Developer · 开发遇阻 | `001-develop-3d1a1029b2` | [requirements.json](runs/rsi-woo2onbk/blockers/round-001/attempt-001/requirements.json) | [development.json](runs/rsi-woo2onbk/blockers/round-001/attempt-001/development.json) |
| 1 | Intake · 阻塞裁决 | `001-triage-4893353669` | [request.json](runs/rsi-woo2onbk/controller/logs/001-triage-4893353669/request.json) | [triage.json](runs/rsi-woo2onbk/blockers/round-001/attempt-001/triage.json) |
| 1 | Developer · 同轮继续开发 | `001-develop-f4246f0db4` | [requirements.json](runs/rsi-woo2onbk/deliveries/round-001/requirements.json) | [development.json](runs/rsi-woo2onbk/deliveries/round-001/development.json) |
| 1 | Reviewer · 独立检视 | `001-review-a0a4d1260a` | [request.json](runs/rsi-woo2onbk/controller/logs/001-review-a0a4d1260a/request.json) | [review.json](runs/rsi-woo2onbk/deliveries/round-001/review.json) |
| 1 | Intake · 验收裁决 | `001-decide-49287455c4` | [request.json](runs/rsi-woo2onbk/controller/logs/001-decide-49287455c4/request.json) | [decision.json](runs/rsi-woo2onbk/deliveries/round-001/decision.json) |
| 2 | Developer · 首次开发答复 | `002-develop-b5111594bc` | [requirements.json](runs/rsi-woo2onbk/deliveries/round-002/requirements.json) | [002-develop-b5111594bc.json](runs/rsi-woo2onbk/agents/developer/outbox/002-develop-b5111594bc.json) |
| 2 | Developer · 恢复后复核 | `002-develop-4b953fdb91` | [requirements.json](runs/rsi-woo2onbk/deliveries/round-002/requirements.json) | [development.json](runs/rsi-woo2onbk/deliveries/round-002/development.json) |
| 2 | Reviewer · 独立检视 | `002-review-daaa29a6a7` | [request.json](runs/rsi-woo2onbk/controller/logs/002-review-daaa29a6a7/request.json) | [review.json](runs/rsi-woo2onbk/deliveries/round-002/review.json) |
| 2 | Intake · 验收裁决 | `002-decide-74116684ca` | [request.json](runs/rsi-woo2onbk/controller/logs/002-decide-74116684ca/request.json) | [decision.json](runs/rsi-woo2onbk/deliveries/round-002/decision.json) |
| 3 | Developer · 开发自测 | `003-develop-bdf07cefb7` | [requirements.json](runs/rsi-woo2onbk/deliveries/round-003/requirements.json) | [development.json](runs/rsi-woo2onbk/deliveries/round-003/development.json) |
| 3 | Reviewer · 独立检视 | `003-review-f925f8453b` | [request.json](runs/rsi-woo2onbk/controller/logs/003-review-f925f8453b/request.json) | [review.json](runs/rsi-woo2onbk/deliveries/round-003/review.json) |
| 3 | Intake · 验收裁决 | `003-decide-cc7149d193` | [request.json](runs/rsi-woo2onbk/controller/logs/003-decide-cc7149d193/request.json) | [decision.json](runs/rsi-woo2onbk/deliveries/round-003/decision.json) |
| 4 | Developer · 开发自测 | `004-develop-e67b2ff9ad` | [requirements.json](runs/rsi-woo2onbk/deliveries/round-004/requirements.json) | [development.json](runs/rsi-woo2onbk/deliveries/round-004/development.json) |
| 4 | Reviewer · 独立检视 | `004-review-3f3765326d` | [request.json](runs/rsi-woo2onbk/controller/logs/004-review-3f3765326d/request.json) | [review.json](runs/rsi-woo2onbk/deliveries/round-004/review.json) |
| 4 | Intake · 验收裁决 | `004-decide-398856577f` | [request.json](runs/rsi-woo2onbk/controller/logs/004-decide-398856577f/request.json) | [decision.json](runs/rsi-woo2onbk/deliveries/round-004/decision.json) |
| 5 | Developer · 开发自测 | `005-develop-6327eb2446` | [requirements.json](runs/rsi-woo2onbk/deliveries/round-005/requirements.json) | [development.json](runs/rsi-woo2onbk/deliveries/round-005/development.json) |
| 5 | Reviewer · 独立检视 | `005-review-25f718de78` | [request.json](runs/rsi-woo2onbk/controller/logs/005-review-25f718de78/request.json) | [review.json](runs/rsi-woo2onbk/deliveries/round-005/review.json) |
| 5 | Intake · 验收裁决 | `005-decide-445b379508` | [request.json](runs/rsi-woo2onbk/controller/logs/005-decide-445b379508/request.json) | [decision.json](runs/rsi-woo2onbk/deliveries/round-005/decision.json) |
| 6 | Developer · 开发自测 | `006-develop-50835a2d95` | [requirements.json](runs/rsi-woo2onbk/deliveries/round-006/requirements.json) | [development.json](runs/rsi-woo2onbk/deliveries/round-006/development.json) |
| 6 | Reviewer · 独立检视 | `006-review-5166b6e996` | [request.json](runs/rsi-woo2onbk/controller/logs/006-review-5166b6e996/request.json) | [review.json](runs/rsi-woo2onbk/deliveries/round-006/review.json) |
| 6 | Intake · 验收裁决 | `006-decide-dad038d24e` | [request.json](runs/rsi-woo2onbk/controller/logs/006-decide-dad038d24e/request.json) | [decision.json](runs/rsi-woo2onbk/deliveries/round-006/decision.json) |
| 7 | Developer · 开发自测 | `007-develop-5aa5f18e21` | [requirements.json](runs/rsi-woo2onbk/deliveries/round-007/requirements.json) | [development.json](runs/rsi-woo2onbk/deliveries/round-007/development.json) |
| 7 | Reviewer · 独立检视 | `007-review-8050bcb083` | [request.json](runs/rsi-woo2onbk/controller/logs/007-review-8050bcb083/request.json) | [review.json](runs/rsi-woo2onbk/deliveries/round-007/review.json) |
| 7 | Intake · 验收裁决 | `007-decide-d6ecdd1631` | [request.json](runs/rsi-woo2onbk/controller/logs/007-decide-d6ecdd1631/request.json) | [decision.json](runs/rsi-woo2onbk/deliveries/round-007/decision.json) |
| 8 | Developer · 开发自测 | `008-develop-1bc145bd0d` | [requirements.json](runs/rsi-woo2onbk/deliveries/round-008/requirements.json) | [development.json](runs/rsi-woo2onbk/deliveries/round-008/development.json) |
| 8 | Reviewer · 独立检视 | `008-review-1c571d7a03` | [request.json](runs/rsi-woo2onbk/controller/logs/008-review-1c571d7a03/request.json) | [review.json](runs/rsi-woo2onbk/deliveries/round-008/review.json) |
| 8 | Intake · 验收裁决 | `008-decide-a4f2dcdfed` | [request.json](runs/rsi-woo2onbk/controller/logs/008-decide-a4f2dcdfed/request.json) | [decision.json](runs/rsi-woo2onbk/deliveries/round-008/decision.json) |
| 9 | Developer · 开发自测 | `009-develop-1022745319` | [requirements.json](runs/rsi-woo2onbk/deliveries/round-009/requirements.json) | [development.json](runs/rsi-woo2onbk/deliveries/round-009/development.json) |
| 9 | Reviewer · 独立检视 | `009-review-a0595c05f6` | [request.json](runs/rsi-woo2onbk/controller/logs/009-review-a0595c05f6/request.json) | [review.json](runs/rsi-woo2onbk/deliveries/round-009/review.json) |
| 9 | Intake · 验收裁决 | `009-decide-8aff46ff82` | [request.json](runs/rsi-woo2onbk/controller/logs/009-decide-8aff46ff82/request.json) | [decision.json](runs/rsi-woo2onbk/deliveries/round-009/decision.json) |

本案例共保留 72 份 JSON，包括原始任务、30 份不同的输入、31 份答复、8 份配对测量记录及 2 份最终核验文件。按 SHA-256 去重，文件名、相对路径及 JSON 原文保持不变。Developer 的 `request.json` 与对应的 `requirements.json` 内容相同，表中链接到后者。第二轮两次开发共用同一份输入。输出优先保留 `blockers/` 和 `deliveries/` 下的归档，首次需求分析及第二轮首次开发答复保留在 `outbox/`。

原始 JSON 内的文件引用以当时的角色工作目录为准。案例未复制角色会话、全部逐卡轨迹、训练资产和项目快照，可复算表中收益，无法单独验证设备全程独占或恢复运行。
