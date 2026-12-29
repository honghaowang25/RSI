# DSV4.1 Host Engram 整图混精训练

[原始任务](task.json)要求 HyperParallel 的 TextTrainer 在保留 CPU 上的 FP32 Host 表、混精和并行配置的情况下，使用 GraphCompiler 联合图训练，并与 eager 逐步比较。

**第 8 轮完成，Intake 判定 35 项要求全部通过。** 在真实八卡 NPU 上，eager 和联合图各完成 20 步。按卡号和步号对齐后，160 对 loss 和 160 对全局梯度范数的最大绝对误差均为 0。可直接查看[八卡主对照](runs/rsi-cet0fi7b/final/evidence/main.json)和[最终裁决](runs/rsi-cet0fi7b/deliveries/round-008/decision.json)。

本案例使用 RSI `ced97782b4e050b2fc8105cac3f34f11eb9b5531` 和 HyperParallel `572604b3a6a20451423f76cc1218cb5325fad914`。归档保留运行目录 `runs/rsi-cet0fi7b/` 下的原始 JSON。这里展示的是该次实验的结果，未重新执行训练。

## 从第一次阻塞到最终验收

Intake 首次给出 13 项要求。Developer 在首轮报告两项阻塞，[Intake 的裁决](runs/rsi-cet0fi7b/blockers/round-001/attempt-001/triage.json)补充了两条验收条件，要求在同一轮继续。

- **R014 逐行更新**。主对照中有 3 行的梯度非零，但应用更新后转回 FP32 时数值仍与更新前相同。Intake 要求逐元素核验 96 个值的舍入结果，区分数值舍入和漏更新。
- **R015 eager 回归**。未修改的基线在原配置下拒绝重复的 Engram 声明。Intake 接受在独立基线上直接构造 Host 表，再与候选的直接构造和双声明路径做三组交叉对照。三组均无差异，原始配置在基线上的失败记录也保留在[验收汇总](runs/rsi-cet0fi7b/final/evidence/review.json)的 `original_failures` 中。

Reviewer 共提出 16 条意见，包括 3 条 P1、12 条 P2 和 1 条 P3。Intake 全部采纳。下表的通过数来自每轮 `decision.json` 的 `acceptance_review.checks`。即使本轮要求全部通过，新发现的问题仍可触发下一轮开发。

| 轮次 | Intake 验收通过数 | Reviewer 意见 | 裁决与后续工作 |
| --- | ---: | --- | --- |
| 1 | 7 / 15 | 2 条 P1、5 条 P2 | 已完成 20 步主对照，仍需补齐步末采样、首次捕图显存、搬运和异常验证等证据 |
| 2 | 26 / 26 | 1 条 P1、2 条 P2 | 补充 Sinkhorn 更新、公开追踪入口的精度校验和存储别名保护 |
| 3 | 29 / 29 | 1 条 P2 | 修复同一前向中多次查表复用行号缓冲区的风险 |
| 4 | 30 / 30 | 1 条 P2 | 核验非整除 FSDP 分片下的全局范数、裁剪和 Host 更新 |
| 5 | 31 / 31 | 2 条 P2 | 处理同步、参数复制及卸载配置被静默忽略的问题 |
| 6 | 33 / 33 | 1 条 P2 | 修复 Host 表首次物化时丢失冻结设置的问题 |
| 7 | 34 / 34 | 1 条 P3 | 修正冻结表未分配 SparseAdam 矩时的 CPU 容量统计 |
| 8 | 35 / 35 | 无 | 容量统计和历史回归通过，Intake 确认 `completed=true` |

## 按调用查看原始输入和输出

共 27 次角色调用，包括 Intake 10 次、Developer 9 次和 Reviewer 8 次。每行链接到该次调用的完整请求和答复。控制器保存的 Developer 请求与 `requirements.json` 相同，输出也常与 `outbox/` 中的文件相同。按 SHA-256 去重后，优先保留 `blockers/` 和 `deliveries/` 下的版本。`final/review_history/` 中与之相同的文件不再重复收录。

| 轮次 | 角色与阶段 | 调用编号 | 输入 | 输出 |
| --- | --- | --- | --- | --- |
| 1 | Intake · 首次分析 | `001-analyze-fac1f41cde` | [request.json](runs/rsi-cet0fi7b/controller/logs/001-analyze-fac1f41cde/request.json) | [001-analyze-fac1f41cde.json](runs/rsi-cet0fi7b/agents/intake/outbox/001-analyze-fac1f41cde.json) |
| 1 | Developer · 开发遇阻 | `001-develop-a7c98fe700` | [requirements.json](runs/rsi-cet0fi7b/blockers/round-001/attempt-001/requirements.json) | [development.json](runs/rsi-cet0fi7b/blockers/round-001/attempt-001/development.json) |
| 1 | Intake · 阻塞裁决 | `001-triage-cd764ff3e9` | [request.json](runs/rsi-cet0fi7b/controller/logs/001-triage-cd764ff3e9/request.json) | [triage.json](runs/rsi-cet0fi7b/blockers/round-001/attempt-001/triage.json) |
| 1 | Developer · 同轮继续开发 | `001-develop-9dbd4eb4f6` | [requirements.json](runs/rsi-cet0fi7b/deliveries/round-001/requirements.json) | [development.json](runs/rsi-cet0fi7b/deliveries/round-001/development.json) |
| 1 | Reviewer · 独立检视 | `001-review-0bc765be8b` | [request.json](runs/rsi-cet0fi7b/controller/logs/001-review-0bc765be8b/request.json) | [review.json](runs/rsi-cet0fi7b/deliveries/round-001/review.json) |
| 1 | Intake · 验收裁决 | `001-decide-46deb4bd34` | [request.json](runs/rsi-cet0fi7b/controller/logs/001-decide-46deb4bd34/request.json) | [decision.json](runs/rsi-cet0fi7b/deliveries/round-001/decision.json) |
| 2 | Developer · 开发与自测 | `002-develop-5245e6df6a` | [requirements.json](runs/rsi-cet0fi7b/deliveries/round-002/requirements.json) | [development.json](runs/rsi-cet0fi7b/deliveries/round-002/development.json) |
| 2 | Reviewer · 独立检视 | `002-review-6cfd829994` | [request.json](runs/rsi-cet0fi7b/controller/logs/002-review-6cfd829994/request.json) | [review.json](runs/rsi-cet0fi7b/deliveries/round-002/review.json) |
| 2 | Intake · 验收裁决 | `002-decide-130efac6d7` | [request.json](runs/rsi-cet0fi7b/controller/logs/002-decide-130efac6d7/request.json) | [decision.json](runs/rsi-cet0fi7b/deliveries/round-002/decision.json) |
| 3 | Developer · 开发与自测 | `003-develop-16142a461a` | [requirements.json](runs/rsi-cet0fi7b/deliveries/round-003/requirements.json) | [development.json](runs/rsi-cet0fi7b/deliveries/round-003/development.json) |
| 3 | Reviewer · 独立检视 | `003-review-ed5b93561f` | [request.json](runs/rsi-cet0fi7b/controller/logs/003-review-ed5b93561f/request.json) | [review.json](runs/rsi-cet0fi7b/deliveries/round-003/review.json) |
| 3 | Intake · 验收裁决 | `003-decide-8c75d33d29` | [request.json](runs/rsi-cet0fi7b/controller/logs/003-decide-8c75d33d29/request.json) | [decision.json](runs/rsi-cet0fi7b/deliveries/round-003/decision.json) |
| 4 | Developer · 开发与自测 | `004-develop-8cc806a4cb` | [requirements.json](runs/rsi-cet0fi7b/deliveries/round-004/requirements.json) | [development.json](runs/rsi-cet0fi7b/deliveries/round-004/development.json) |
| 4 | Reviewer · 独立检视 | `004-review-0c08d38bd3` | [request.json](runs/rsi-cet0fi7b/controller/logs/004-review-0c08d38bd3/request.json) | [review.json](runs/rsi-cet0fi7b/deliveries/round-004/review.json) |
| 4 | Intake · 验收裁决 | `004-decide-197dc15053` | [request.json](runs/rsi-cet0fi7b/controller/logs/004-decide-197dc15053/request.json) | [decision.json](runs/rsi-cet0fi7b/deliveries/round-004/decision.json) |
| 5 | Developer · 开发与自测 | `005-develop-4df329526d` | [requirements.json](runs/rsi-cet0fi7b/deliveries/round-005/requirements.json) | [development.json](runs/rsi-cet0fi7b/deliveries/round-005/development.json) |
| 5 | Reviewer · 独立检视 | `005-review-db723ca81d` | [request.json](runs/rsi-cet0fi7b/controller/logs/005-review-db723ca81d/request.json) | [review.json](runs/rsi-cet0fi7b/deliveries/round-005/review.json) |
| 5 | Intake · 验收裁决 | `005-decide-2707c87cb7` | [request.json](runs/rsi-cet0fi7b/controller/logs/005-decide-2707c87cb7/request.json) | [decision.json](runs/rsi-cet0fi7b/deliveries/round-005/decision.json) |
| 6 | Developer · 开发与自测 | `006-develop-119c4fb840` | [requirements.json](runs/rsi-cet0fi7b/deliveries/round-006/requirements.json) | [development.json](runs/rsi-cet0fi7b/deliveries/round-006/development.json) |
| 6 | Reviewer · 独立检视 | `006-review-b3de179d0d` | [request.json](runs/rsi-cet0fi7b/controller/logs/006-review-b3de179d0d/request.json) | [review.json](runs/rsi-cet0fi7b/deliveries/round-006/review.json) |
| 6 | Intake · 验收裁决 | `006-decide-aff2b92d5d` | [request.json](runs/rsi-cet0fi7b/controller/logs/006-decide-aff2b92d5d/request.json) | [decision.json](runs/rsi-cet0fi7b/deliveries/round-006/decision.json) |
| 7 | Developer · 开发与自测 | `007-develop-50bab3381d` | [requirements.json](runs/rsi-cet0fi7b/deliveries/round-007/requirements.json) | [development.json](runs/rsi-cet0fi7b/deliveries/round-007/development.json) |
| 7 | Reviewer · 独立检视 | `007-review-93aca48bbc` | [request.json](runs/rsi-cet0fi7b/controller/logs/007-review-93aca48bbc/request.json) | [review.json](runs/rsi-cet0fi7b/deliveries/round-007/review.json) |
| 7 | Intake · 验收裁决 | `007-decide-ee01f855d4` | [request.json](runs/rsi-cet0fi7b/controller/logs/007-decide-ee01f855d4/request.json) | [decision.json](runs/rsi-cet0fi7b/deliveries/round-007/decision.json) |
| 8 | Developer · 开发与自测 | `008-develop-1a0e05155c` | [requirements.json](runs/rsi-cet0fi7b/deliveries/round-008/requirements.json) | [development.json](runs/rsi-cet0fi7b/deliveries/round-008/development.json) |
| 8 | Reviewer · 独立检视 | `008-review-8d1ea1b935` | [request.json](runs/rsi-cet0fi7b/controller/logs/008-review-8d1ea1b935/request.json) | [review.json](runs/rsi-cet0fi7b/deliveries/round-008/review.json) |
| 8 | Intake · 验收裁决 | `008-decide-576e07fa20` | [request.json](runs/rsi-cet0fi7b/controller/logs/008-decide-576e07fa20/request.json) | [decision.json](runs/rsi-cet0fi7b/deliveries/round-008/decision.json) |

## 复核八卡验收结果

主对照使用 8 张 Ascend910_9362 和 100,776 行、每行 32 个元素的缩桶表。以下 5 份文件来自最后一轮的 `final/evidence/`。这里的 `review.json` 是 Developer 的验收汇总，Reviewer 的独立代码意见见各轮 `deliveries/round-NNN/review.json`。

| 原始文件 | 内容和核对方法 |
| --- | --- |
| [main.json](runs/rsi-cet0fi7b/final/evidence/main.json) | `pairs` 每行前 6 个值依次为卡号、步号、eager loss、联合图 loss、eager 全局梯度范数、联合图全局梯度范数。`coverage` 记录裁剪前后梯度、Host 行更新和步末参数的核验次数。`peaks`、`moves` 和 `allocations` 记录显存与搬运。 |
| [recompute.json](runs/rsi-cet0fi7b/final/evidence/recompute.json) | `eager_off`、`joint_off` 和 `both_off` 分别比较两种模式开关重计算的影响及两者均关闭时的结果。各组覆盖 8 卡 × 2 步。 |
| [bucket.json](runs/rsi-cet0fi7b/final/evidence/bucket.json) | 记录表从 100,776 行扩大到 338,686 行时的请求数、命中行数、逐卡峰值、分配和搬运统计。 |
| [device.json](runs/rsi-cet0fi7b/final/evidence/device.json) | 设备侧 Engram 的 8 卡 × 2 步回归检查，包含查表、更新、作业退出码与差异列表。 |
| [review.json](runs/rsi-cet0fi7b/final/evidence/review.json) | `results` 汇总 35 项要求，`comparisons` 记录 3 组 eager 回归和主对照。另含 31 个验收作业、261 份原始文件的哈希及 64 个故障反例的检查结果。 |

**证据范围**。显存观察覆盖框架张量和 NPU 分配器，未覆盖驱动私有工作区。实验没有训练原始规模大表。第 8 轮 Reviewer 另有一项扩展 CPU 测试因基线和候选共有的 `cpuinfo` 初始化问题未完成，详见[独立检视报告](runs/rsi-cet0fi7b/deliveries/round-008/review.json)。

案例包含 1 份原始任务、54 份 Agent 输入输出和 5 份验收 JSON。文件内的引用仍指向原实验工作区。逐卡原始日志、工程快照、脚本、模型资产及私有会话未随案例分发，不能据此直接恢复运行。
