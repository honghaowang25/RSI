# 案例与文件索引

[返回快速启动](../README.md)

两个案例均保留运行时的相对路径、文件名和 JSON 原文。案例中的 Intake 即当前的 Leader，历史路径仍为 `agents/intake/`。相同内容只收录一次，点击案例名称可按调用顺序查看输入和输出。

| 案例 | 覆盖范围 | 不同输入 | 不同输出 | 验收或测量结果 | 文件总数 |
| --- | --- | ---: | ---: | ---: | ---: |
| [DSV4.1 Host Engram 整图混精训练](../examples/dsv41-host-engram/README.md) | 完整 8 轮，35 项通过 | 27 | 27 | 5 | 61 |
| [DSV4.1 整网 MFU 优化](../examples/dsv41-mfu/README.md) | 完整 9 轮，30 项通过 | 30 | 31 | 10 | 73 |

每个案例的文件总数另含 1 份原始任务和 1 份说明。

### Host Engram 整图混精训练

先看[首轮阻塞裁决](../examples/dsv41-host-engram/runs/rsi-cet0fi7b/blockers/round-001/attempt-001/triage.json)，再看[第 8 轮最终裁决](../examples/dsv41-host-engram/runs/rsi-cet0fi7b/deliveries/round-008/decision.json)。[八卡主对照](../examples/dsv41-host-engram/runs/rsi-cet0fi7b/final/evidence/main.json)记录了 eager 和联合图在 8 张 NPU 上连续 20 步的 160 对 loss 和全局梯度范数，两项均逐值一致。

<details>
<summary>展开查看 Host Engram 文件树和每个文件的用途（60 个 JSON、1 份 README）</summary>

```text
RSI/
└── examples/dsv41-host-engram/
    ├── README.md                                     8 轮进展、27 次调用的输入输出索引和验收说明
    ├── task.json                                     用户提交的 Host Engram 整图混精训练需求
    └── runs/rsi-cet0fi7b/
        ├── agents/intake/outbox/
        │   └── 001-analyze-fac1f41cde.json           Leader 最初提出的 13 项需求和验收条件
        ├── controller/logs/
        │   ├── 001-analyze-fac1f41cde/request.json   第 1 轮首次需求分析请求和固定目标
        │   ├── 001-triage-cd764ff3e9/request.json    第 1 轮的两项阻塞及 Leader 裁决请求
        │   ├── 001-review-0bc765be8b/request.json    第 1 轮首轮独立检视请求
        │   ├── 001-decide-46deb4bd34/request.json    第 1 轮裁决请求、本轮要求与检视意见
        │   ├── 002-review-6cfd829994/request.json    第 2 轮复审请求及历轮已采纳意见
        │   ├── 002-decide-130efac6d7/request.json    第 2 轮裁决请求、本轮要求与检视意见
        │   ├── 003-review-ed5b93561f/request.json    第 3 轮复审请求及历轮已采纳意见
        │   ├── 003-decide-8c75d33d29/request.json    第 3 轮裁决请求、本轮要求与检视意见
        │   ├── 004-review-0c08d38bd3/request.json    第 4 轮复审请求及历轮已采纳意见
        │   ├── 004-decide-197dc15053/request.json    第 4 轮裁决请求、本轮要求与检视意见
        │   ├── 005-review-db723ca81d/request.json    第 5 轮复审请求及历轮已采纳意见
        │   ├── 005-decide-2707c87cb7/request.json    第 5 轮裁决请求、本轮要求与检视意见
        │   ├── 006-review-b3de179d0d/request.json    第 6 轮复审请求及历轮已采纳意见
        │   ├── 006-decide-aff2b92d5d/request.json    第 6 轮裁决请求、本轮要求与检视意见
        │   ├── 007-review-93aca48bbc/request.json    第 7 轮复审请求及历轮已采纳意见
        │   ├── 007-decide-ee01f855d4/request.json    第 7 轮裁决请求、本轮要求与检视意见
        │   ├── 008-review-8d1ea1b935/request.json    第 8 轮复审请求及历轮已采纳意见
        │   └── 008-decide-576e07fa20/request.json    第 8 轮裁决请求、本轮要求与检视意见
        ├── blockers/round-001/attempt-001/
        │   ├── requirements.json                     首次开发的 13 项要求
        │   ├── development.json                      FP32 舍入和基线回归的阻塞报告
        │   └── triage.json                           继续本轮的依据和追加的 R014、R015
        ├── deliveries/
        │   ├── round-001/
        │   │   ├── requirements.json                 R001 至 R015 和阻塞裁决
        │   │   ├── development.json                  整图训练和首轮八卡自测
        │   │   ├── review.json                       2 条 P1、5 条 P2
        │   │   └── decision.json                     采纳 7 条意见，补充 R016 至 R026
        │   ├── round-002/
        │   │   ├── requirements.json                 11 项新需求和 15 项回归
        │   │   ├── development.json                  采样、显存、搬运和跨卡异常复验
        │   │   ├── review.json                       1 条 P1、2 条 P2
        │   │   └── decision.json                     补充优化器、追踪入口和存储别名检查
        │   ├── round-003/
        │   │   ├── requirements.json                 3 项新需求和 26 项回归
        │   │   ├── development.json                  优化器、追踪和存储别名修复
        │   │   ├── review.json                       1 条 P2，行号缓冲区复用
        │   │   └── decision.json                     追加 R030，要求复验共享缓冲区
        │   ├── round-004/
        │   │   ├── requirements.json                 R030 和 29 项回归
        │   │   ├── development.json                  共享行号缓冲区的修复与验证
        │   │   ├── review.json                       1 条 P2，非整除分片
        │   │   └── decision.json                     追加 R031，要求核验范数和裁剪
        │   ├── round-005/
        │   │   ├── requirements.json                 R031 和 30 项回归
        │   │   ├── development.json                  非整除分片修复与精度验证
        │   │   ├── review.json                       2 条 P2，配置未生效
        │   │   └── decision.json                     追加 R032、R033，要求处理不支持的配置
        │   ├── round-006/
        │   │   ├── requirements.json                 R032、R033 和 31 项回归
        │   │   ├── development.json                  同步、参数复制和卸载配置检查
        │   │   ├── review.json                       1 条 P2，冻结状态丢失
        │   │   └── decision.json                     追加 R034，要求保留冻结设置
        │   ├── round-007/
        │   │   ├── requirements.json                 R034 和 33 项回归
        │   │   ├── development.json                  冻结表修复和训练复验
        │   │   ├── review.json                       1 条 P3，CPU 容量高估
        │   │   └── decision.json                     追加 R035，要求修复容量统计
        │   └── round-008/
        │       ├── requirements.json                 R035 和 34 项回归
        │       ├── development.json                  CPU 容量修复和最终回归结果
        │       ├── review.json                       无新增意见，记录扩展测试限制
        │       └── decision.json                     35 项通过，Leader 确认完成
        └── final/evidence/
            ├── main.json                             八卡 20 步的精度、梯度、显存及搬运记录
            ├── recompute.json                        3 组重计算开关对照
            ├── bucket.json                           扩桶前后的请求、命中行与显存对照
            ├── device.json                           设备侧 Engram 回归结果
            └── review.json                           验收汇总、作业索引、反例及证据哈希
```

</details>

### DSV4.1 整网 MFU 优化

[第 8 轮八卡实测](../examples/dsv41-mfu/runs/rsi-woo2onbk/deliveries/round-008/evidence/series.json)显示，Cast 相对原始基线的整网 MFU 提升 11.918239%，独立复测提升 **12.390935%**。[第 9 轮裁决](../examples/dsv41-mfu/runs/rsi-woo2onbk/deliveries/round-009/decision.json)确认补充测试通过，训练代码和计时入口保持一致，沿用第 8 轮数据。可[按调用查看原始输入和输出](../examples/dsv41-mfu/README.md#按调用查看原始输入和输出)。

<details>
<summary>展开查看性能优化文件树和每个文件的用途（72 个 JSON、1 份 README）</summary>

```text
RSI/
└── examples/dsv41-mfu/
    ├── README.md                                     9 轮进展、31 次调用的输入输出索引和 MFU 复算方法
    ├── task.json                                     16 专家整图训练的原始性能目标
    └── runs/rsi-woo2onbk/
        ├── agents/
        │   ├── intake/outbox/
        │   │   └── 001-analyze-bcc13dde90.json       Leader 首次分析、验收条件及约束
        │   └── developer/outbox/
        │       └── 002-develop-b5111594bc.json       第二轮首次答复，保留快照报错前的自测结果
        ├── controller/logs/
        │   ├── 001-analyze-bcc13dde90/request.json   第 1 轮需求分析请求和固定目标
        │   ├── 001-triage-4893353669/request.json    第 1 轮作业中断与阻塞裁决请求
        │   ├── 001-review-a0a4d1260a/request.json    第 1 轮独立检视请求
        │   ├── 001-decide-49287455c4/request.json    第 1 轮裁决请求、本轮要求与检视意见
        │   ├── 002-review-daaa29a6a7/request.json    第 2 轮复审请求及已采纳的历史意见
        │   ├── 002-decide-74116684ca/request.json    第 2 轮裁决请求、本轮要求与检视意见
        │   ├── 003-review-f925f8453b/request.json    第 3 轮复审请求及已采纳的历史意见
        │   ├── 003-decide-cc7149d193/request.json    第 3 轮裁决请求、本轮要求与检视意见
        │   ├── 004-review-3f3765326d/request.json    第 4 轮复审请求及已采纳的历史意见
        │   ├── 004-decide-398856577f/request.json    第 4 轮裁决请求、本轮要求与检视意见
        │   ├── 005-review-25f718de78/request.json    第 5 轮复审请求及已采纳的历史意见
        │   ├── 005-decide-445b379508/request.json    第 5 轮裁决请求、本轮要求与检视意见
        │   ├── 006-review-5166b6e996/request.json    第 6 轮复审请求及已采纳的历史意见
        │   ├── 006-decide-dad038d24e/request.json    第 6 轮裁决请求、本轮要求与检视意见
        │   ├── 007-review-8050bcb083/request.json    第 7 轮复审请求及已采纳的历史意见
        │   ├── 007-decide-d6ecdd1631/request.json    第 7 轮裁决请求、本轮要求与检视意见
        │   ├── 008-review-1c571d7a03/request.json    第 8 轮复审请求及已采纳的历史意见
        │   ├── 008-decide-a4f2dcdfed/request.json    第 8 轮裁决请求、本轮要求与检视意见
        │   ├── 009-review-a0595c05f6/request.json    第 9 轮复审请求及已采纳的历史意见
        │   └── 009-decide-8aff46ff82/request.json    第 9 轮裁决请求、本轮要求与检视意见
        ├── blockers/round-001/attempt-001/
        │   ├── requirements.json                     首次开发收到的 6 项需求
        │   ├── development.json                      训练作业中断前的自测记录和阻塞报告
        │   └── triage.json                           Leader 继续本轮的依据和 3 项追加要求
        ├── deliveries/
        │   ├── round-001/
        │   │   ├── requirements.json                 9 项需求和首轮阻塞裁决
        │   │   ├── development.json                  0.25 GiB 参数预取和八卡自测
        │   │   ├── review.json                       1 条 P3，配方测试覆盖不足
        │   │   ├── decision.json                     接受预取版 P，要求补充回归测试
        │   │   └── evidence/verdict.json             首轮增量与噪声，共 8 对测量
        │   ├── round-002/
        │   │   ├── requirements.json                 2 项新需求和 9 项回归
        │   │   ├── development.json                  分块复用 FP32 键表和补充自测
        │   │   ├── review.json                       2 条 P2，动态图复用和配方路径
        │   │   ├── decision.json                     复测未达标，保留预取版 P
        │   │   └── evidence/series.json              增量、累计及独立复测，共 15 对
        │   ├── round-003/
        │   │   ├── requirements.json                 3 项新需求和 11 项回归
        │   │   ├── development.json                  动态键数和独立安装修复，Stable 实测
        │   │   ├── review.json                       3 条 P2，数值溢出、接口和估算问题
        │   │   ├── decision.json                     要求修复 RMSNorm 和显存汇总
        │   │   └── evidence/series.json              Stable 增量和累计，共 10 对
        │   ├── round-004/
        │   │   ├── requirements.json                 5 项新需求和 14 项回归
        │   │   ├── development.json                  RMSNorm 和显存修复，Safe 实测
        │   │   ├── review.json                       2 条 P2、1 条 P3，资源估算和测试兼容性
        │   │   ├── decision.json                     要求修复估算及纯 CPU 回归问题
        │   │   └── evidence/series.json              Safe 增量和累计，共 10 对
        │   ├── round-005/
        │   │   ├── requirements.json                 4 项新需求和 19 项回归
        │   │   ├── development.json                  估算和测试兼容性修复，Census 实测
        │   │   ├── review.json                       1 条 P2、1 条 P3，动态补齐和 Pylint
        │   │   ├── decision.json                     按未舍入收益判定未达 10%
        │   │   └── evidence/series.json              Census 增量和累计，共 10 对
        │   ├── round-006/
        │   │   ├── requirements.json                 3 项新需求和 23 项回归
        │   │   ├── development.json                  动态图回放和 Pylint 修复，Replay 实测
        │   │   ├── review.json                       1 条 P3，Lizard 增量检查失败
        │   │   ├── decision.json                     复测未达标，要求降低函数复杂度
        │   │   └── evidence/series.json              Replay 增量、累计及独立复测，共 15 对
        │   ├── round-007/
        │   │   ├── requirements.json                 2 项新需求和 26 项回归
        │   │   ├── development.json                  函数复杂度修复和 Axis 实测
        │   │   ├── review.json                       无新增意见，记录历轮意见复核结果
        │   │   ├── decision.json                     接受 Axis 为下一轮比较基线
        │   │   └── evidence/series.json              Axis 增量和累计，共 10 对
        │   ├── round-008/
        │   │   ├── requirements.json                 1 项新需求和 28 项回归
        │   │   ├── development.json                  稀疏注意力切片与 BF16 转换重排
        │   │   ├── review.json                       1 条 P3，NPU BF16 分支缺少测试
        │   │   ├── decision.json                     性能达标，补测后再交付
        │   │   └── evidence/series.json              Cast 增量、累计及独立复测，共 15 对
        │   └── round-009/
        │       ├── requirements.json                 1 项新需求和 29 项回归
        │       ├── development.json                  新增 NPU BF16 测试及历史数据复算
        │       ├── review.json                       复核 R8-01，无新增意见
        │       └── decision.json                     30 项通过，Leader 确认完成
        └── final/evidence/
            ├── identity.json                         实测版与测试补充版的源码、配方和作业身份核对
            └── delivery.json                         30 项验收索引、测试覆盖和最终收益复算
```

</details>

自己启动任务后，可对照[实际运行的 Agent 产物文件树](workflow.md#实际运行的-agent-产物文件树)查找完整记录。

<details>
<summary>展开查看框架文件的用途，包括 23 个角色技能及配套文件</summary>

```text
RSI/
├── README.md                           启动、角色分工、产物和恢复说明
├── .gitignore                          排除本地任务、运行目录、缓存和日志
├── task.example.json                   最小功能开发任务示例
├── install.sh                          安装、更新及隔离路径检查
├── config.example.json                 角色模型及推理强度示例
├── settings.py                         显式配置与参数校验
├── doctor.py                           环境诊断及隔离探测
├── recovery.py                         临时传输故障的有限重试
├── rsi.py                              命令行入口、环境检查、预检和恢复
├── agents.py                           Codex 调用、会话复用和角色隔离
├── flow.py                             阶段调度、交付校验、裁决记录和最终导出
├── npu.py                              Developer 训练命令、设备占用检查和作业管理
├── training_box.py                     训练进程的挂载、网络隔离和系统调用限制
├── preflight.py                        八卡 HCCL 通信及前向、反向、参数更新预检
├── tests/
│   ├── test_flow.py                    用模拟角色和真实 Git 快照验证开发流程
│   ├── test_doctor.py                  环境诊断
│   ├── test_install.py                 安装与升级
│   ├── test_portable_cli.py            模拟 CLI 验证两轮和会话恢复
│   ├── test_recovery.py                故障重试边界
│   ├── test_settings.py                模型配置、参数和运行锁
│   └── test_tools.py                   验证会话、训练命令和预检工具
└── .agents/skills/
    ├── rsi-leader/                     Leader，3 个文件
    │   ├── SKILL.md                    需求分析、阻塞处理、验收和裁决规则
    │   ├── performance-planning/SKILL.md   性能基线、阶段门槛和总目标确认
    │   └── graph-opportunities/SKILL.md    从计算图和 Prof 设计优化实验
    ├── rsi-developer/                  Developer，4 个文件
    │   ├── SKILL.md                    开发、自测、报告和返工规则
    │   ├── training-optimization/SKILL.md  训练优化实现与对照实验
    │   ├── ascend-profiling/SKILL.md       Ascend Prof 采集和关键路径分析
    │   └── memory-optimization/SKILL.md    显存峰值、张量生命周期和优化验证
    └── rsi-reviewer/                   Reviewer，16 个文件
        ├── SKILL.md                    独立检视范围、复审和意见格式
        └── independent-code-review/
            ├── SKILL.md                独立检视流程与证据要求
            ├── agents/openai.yaml      技能名称、说明和默认调用提示
            ├── scripts/collect-review-context.py  收集 Git 变更范围并输出 JSON
            └── references/
                ├── review-standards.md         检视标准
                ├── risk-analysis.md            风险分析与优先级
                ├── counterexample-design.md    反例设计与验证
                ├── severity-classification.md  意见严重度分级
                └── domains/
                    ├── api-compatibility.md      API 与配置兼容性
                    ├── compiler.md               编译器与运行时
                    ├── concurrency.md            并发与同步
                    ├── data-persistence.md       数据持久化与恢复
                    ├── distributed-systems.md    分布式系统
                    ├── distributed-training.md   分布式训练
                    ├── memory-management.md      内存管理与资源生命周期
                    └── numerical-computing.md    数值计算与精度
```

</details>
