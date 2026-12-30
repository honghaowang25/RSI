# RSI · 固定目标的自主开发与检视

用户提供一条开发目标。Intake 拆解目标并制定文字验收条件，Developer 自行写脚本、实现、运行验收和修复，Reviewer 专注独立代码检视。Intake 在同一次裁决中检视验收材料、裁决代码意见。只有原始目标和全部有效需求通过验收，且 Intake 确认无需继续修改，才生成 `final/`。

## 仓库文件树与 Agent 产物

仓库共 **168 个文件**。两个案例均保留运行时的相对路径、文件名和 JSON 原文。相同内容只收录一次，点击案例名称可按调用顺序查看输入和输出。

| 案例 | 覆盖范围 | 不同输入 | 不同输出 | 验收或测量结果 | 文件总数 |
| --- | --- | ---: | ---: | ---: | ---: |
| [DSV4.1 Host Engram 整图混精训练](examples/dsv41-host-engram/README.md) | 完整 8 轮，35 项通过 | 27 | 27 | 5 | 61 |
| [DSV4.1 整网 MFU 优化](examples/dsv41-mfu/README.md) | 完整 9 轮，30 项通过 | 30 | 31 | 10 | 73 |

每个案例的文件总数另含 1 份原始任务和 1 份说明。其余 34 个文件是 RSI 代码、角色技能、测试和说明。

### Host Engram 整图混精训练

先看[首轮阻塞裁决](examples/dsv41-host-engram/runs/rsi-cet0fi7b/blockers/round-001/attempt-001/triage.json)，再看[第 8 轮最终裁决](examples/dsv41-host-engram/runs/rsi-cet0fi7b/deliveries/round-008/decision.json)。[八卡主对照](examples/dsv41-host-engram/runs/rsi-cet0fi7b/final/evidence/main.json)记录了 eager 和联合图在 8 张 NPU 上连续 20 步的 160 对 loss 和全局梯度范数，两项均逐值一致。

<details>
<summary>展开查看 Host Engram 文件树和每个文件的用途（60 个 JSON、1 份 README）</summary>

```text
RSI/
└── examples/dsv41-host-engram/
    ├── README.md                                     8 轮进展、27 次调用的输入输出索引和验收说明
    ├── task.json                                     用户提交的 Host Engram 整图混精训练需求
    └── runs/rsi-cet0fi7b/
        ├── agents/intake/outbox/
        │   └── 001-analyze-fac1f41cde.json           Intake 最初提出的 13 项需求和验收条件
        ├── controller/logs/
        │   ├── 001-analyze-fac1f41cde/request.json   第 1 轮首次需求分析请求和固定目标
        │   ├── 001-triage-cd764ff3e9/request.json    第 1 轮的两项阻塞及 Intake 裁决请求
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
        │       └── decision.json                     35 项通过，Intake 确认完成
        └── final/evidence/
            ├── main.json                             八卡 20 步的精度、梯度、显存及搬运记录
            ├── recompute.json                        3 组重计算开关对照
            ├── bucket.json                           扩桶前后的请求、命中行与显存对照
            ├── device.json                           设备侧 Engram 回归结果
            └── review.json                           验收汇总、作业索引、反例及证据哈希
```

</details>

### DSV4.1 整网 MFU 优化

[第 8 轮八卡实测](examples/dsv41-mfu/runs/rsi-woo2onbk/deliveries/round-008/evidence/series.json)显示，Cast 相对原始基线的整网 MFU 提升 11.918239%，独立复测提升 **12.390935%**。[第 9 轮裁决](examples/dsv41-mfu/runs/rsi-woo2onbk/deliveries/round-009/decision.json)确认补充测试通过，训练代码和计时入口保持一致，沿用第 8 轮数据。可[按调用查看原始输入和输出](examples/dsv41-mfu/README.md#按调用查看原始输入和输出)。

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
        │   │   └── 001-analyze-bcc13dde90.json       Intake 首次分析、验收条件及约束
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
        │   └── triage.json                           Intake 继续本轮的依据和 3 项追加要求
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
        │       └── decision.json                     30 项通过，Intake 确认完成
        └── final/evidence/
            ├── identity.json                         实测版与测试补充版的源码、配方和作业身份核对
            └── delivery.json                         30 项验收索引、测试覆盖和最终收益复算
```

</details>

自己启动任务后，可对照[实际运行的 Agent 产物文件树](#实际运行的-agent-产物文件树)查找完整记录。

<details>
<summary>展开查看仓库其余 34 个文件的用途，包括 23 个角色技能及配套文件</summary>

```text
RSI/
├── README.md                           启动、角色分工、产物和恢复说明
├── .gitignore                          排除本地任务、运行目录、缓存和日志
├── task.example.json                   最小功能开发任务示例
├── rsi.py                              命令行入口、环境检查、预检和恢复
├── agents.py                           Codex 调用、会话复用和角色隔离
├── flow.py                             阶段调度、交付校验、裁决记录和最终导出
├── npu.py                              Developer 训练命令、设备占用检查和作业管理
├── training_box.py                     训练进程的挂载、网络隔离和系统调用限制
├── preflight.py                        八卡 HCCL 通信及前向、反向、参数更新预检
├── tests/
│   ├── test_flow.py                    用模拟角色和真实 Git 快照验证开发流程
│   └── test_tools.py                   验证会话、训练命令和预检工具
└── .agents/skills/
    ├── rsi-intake/                     Intake，3 个文件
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

## 快速启动

Intake、Developer 和 Reviewer 的每次 Codex 调用都由 `agents.py` 指定模型 `gpt-6.3-astra` 和推理强度 `ultra`，包括预检与会话恢复。运行环境的 Codex CLI 和账号需要支持这组设置。控制器不会在调用失败后改用其他模型或强度。

在 Linux 上准备 Python 3.10+、Git、已登录且支持 `exec resume` 和 `--output-schema` 的 Codex CLI，以及可用的 bubblewrap（`bwrap`，也可由 CLI 附带）。运行环境须允许创建隔离所需的命名空间和挂载。控制器只依赖 Python 标准库。以下命令在 RSI 目录执行。

1. 将目标项目检出到本地，确认所需版本已提交。`--repo` 接受本地 Git 仓库路径，默认是当前目录。控制器从启动时的 `HEAD` 创建独立副本并移除远端，未提交的改动不会进入基线。当前只支持普通 Git 文件，不支持符号链接和子模块。
2. 复制 `task.example.json` 为 `task.json`，只填一个非空字符串字段 `requirement`。可在目标里写明精度、性能等业务约束，无需另交测试命令。

```json
{
  "requirement": "在项目根目录新增 math_utils.py，实现支持负数的 add(a, b) 函数。"
}
```

3. 运行普通项目任务。需要八卡训练的项目请用下一节的命令。

```sh
REPO=/workspace/target
RUNS=/workspace/rsi-runs
python rsi.py task.json --repo "$REPO" --runs "$RUNS" --rounds 1
```

第一行打印本次运行目录 `rsi-*` 的绝对路径，随后打印角色、阶段和调用编号。`--runs` 默认是 `runs/`。`--rounds` 默认 5，表示允许的总轮数。`--rounds 1` 允许 Developer 在首轮内多次修复、重测和请求 Intake 裁决阻塞。只有检视后 Intake 要求返工才进入下一轮。`--timeout` 默认 7200 秒，分别限制每次角色调用，包含该角色等待训练的时间。

## 在 wln 容器中先做八卡预检

在已获授权、已分配设备的 **wln 容器内** 执行命令。`--wln` 启用 Developer 专用训练工具，不负责登录或创建容器。请事先确认以下条件。

- 容器内的启动进程具有 root 身份，可运行 `unshare`、`mount`、`chroot`，可使用 `libseccomp.so.2`。容器内可访问已分配的 Ascend 设备、驱动和 `npu-smi`，已加载 CANN 环境（含 `ASCEND_HOME_PATH`），所用 Python 环境可导入 `torch` 和 `torch_npu`。
- `ASCEND_RT_VISIBLE_DEVICES` 由实际分配决定，值为八个不同的十进制设备编号，按使用顺序用英文逗号连接，不含空格。工具会尝试锁定设备并检查板卡空闲状态，默认最多等待 1200 秒，可通过 `RSI_DEVICE_WAIT` 调整。
- `--assets` 指向独立的只读输入目录，按任务准备模型配置、分词器、数据及其他离线资产。可用 `config.yaml` 说明资源布局，训练脚本中以 `/resources` 引用。`--assets` 和 `--runs` 选用 `/tmp` 以外的独立真实路径，不得互相包含。请只放本任务需要的材料。

```sh
REPO=/workspace/target
RUNS=/workspace/rsi-runs
ASSETS=/workspace/task-assets
: "${ASCEND_RT_VISIBLE_DEVICES:?请先设置已分配的八卡编号}"
python rsi.py --preflight --wln --assets "$ASSETS" --runs "$RUNS" &&
python rsi.py task.json --repo "$REPO" --wln --assets "$ASSETS" \
  --runs "$RUNS" --rounds 1 --timeout 14400
```

预检与正式任务是两个独立会话。上面的 `&&` 使预检失败时停止，单独启动正式任务不会自动执行预检。

预检让 Developer 通过训练工具运行仓库自带的 `preflight.py`。控制器检查脚本是否保持原样、进程退出码以及八个 rank 的记录，包括 HCCL 后端、三步 SGD、损失下降和预期权重。成功时在 `probe-*/verified.json` 记录作业编号和逐卡数据。预检仅验证这条八卡训练通路，具体模型、精度和显存目标仍由 Developer 在正式任务中验证。

预检失败时，先查看 `probe-*/controller/preflight.json` 里的 Developer 报告，再查 `controller/jobs/<作业编号>/status.json`、`run.log` 和 `output/rank-*.json`。若角色尚未启动或没有提交作业，查看终端报错和 `controller/logs/<调用编号>/stderr.log`。

### Developer 如何使用 NPU

普通角色 shell 不直接挂载 NPU。启用 `--wln` 后，只有 Developer 能把自编脚本放在 `/work/acceptance/scripts/`，从自己的 `/work` 发起以下类型的调用。这里的文件名仅为示例。

```sh
python /npu.py --ranks 8 --timeout 1800 train.py
python /npu.py --baseline --ranks 8 --timeout 1800 train.py
```

默认用本轮代码，`--baseline` 切换到原始基线。`--ranks` 支持 1、2、4、8 个本机分布式进程，0 表示直接运行 Python 并保留八卡可见。脚本参数放在文件名之后。单次作业超时为 1 至 7200 秒，默认 1800 秒。

训练进程在单独的命名空间中运行，仅启用本机回环网络。`/project`（工作目录）、`/acceptance`、`/resources` 和 `/jobs` 只读。持久输出写入 `/output`（`$RSI_OUTPUT`），临时文件写入 `/tmp`。Developer 可从 `/work/jobs/<作业编号>/` 读取命令、退出状态、日志和输出，再挑选必要证据放进当轮实验目录。分卡占用检查在进入训练环境前执行。训练环境内可能无法调用 `npu-smi info`，可用框架内的逐卡峰值统计等接口记录资源用量。作业退出码仅表示进程执行结果。

### 训练性能优化示例

在 `requirement` 中写明目标网络、比较基线、整网目标和每轮接受阈值即可。[DSV4.1 性能案例](examples/dsv41-mfu/README.md)展示三个角色如何处理训练中断、复核收益、修复回归并完成九轮验收。案例保留逐次调用的输入输出、八轮配对测量和最终复核记录。

- Intake 用[性能需求与裁决](.agents/skills/rsi-intake/performance-planning/SKILL.md)明确比较口径，结合[计算图与 Prof 分析](.agents/skills/rsi-intake/graph-opportunities/SKILL.md)给出可验证的阶段需求。
- Developer 按[性能实验与实现](.agents/skills/rsi-developer/training-optimization/SKILL.md)开展对照实验，按需使用 [Ascend Prof 采集与分析](.agents/skills/rsi-developer/ascend-profiling/SKILL.md)和[显存诊断与优化](.agents/skills/rsi-developer/memory-optimization/SKILL.md)。

## 一轮如何流转

| 阶段 | 角色收到的内容 | 角色负责的输出 |
| --- | --- | --- |
| `analyze` · Intake | 固定的原始目标 | 提炼需求编号、描述、文字验收条件和约束，初始 `sources` 为空。保留明确约束，避免将参考背景、示例或估算自行升级为硬性要求 |
| `develop` · Developer | 本轮任务、历史回归项、累计约束、上次结果及持续保留的项目副本 | 代码、验收脚本和配置、实测证据、逐项报告。全部自测通过后送审，有未解阻塞时用 `blocked` 请求 Intake 裁决 |
| `triage` · Intake（仅阻塞时） | 原始目标、部分交付快照及阻塞依据 | 将仍可推进的工作发回 Developer，或明确所需外部条件后暂停。两种情况均保留当前轮次 |
| `review` · Reviewer | 原始目标、基线、候选项目、累计补丁、历轮已采纳代码意见 | 独立检视代码及项目自身测试，报告触发条件、位置、依据、影响和建议。零意见也交回 Intake |
| `decide` · Intake | 原始目标、全部有效需求、完整交付快照和代码意见 | 独立检视验收，逐条裁决代码意见，给出下一轮需求或确认完成 |

无阻塞时，首轮依次调用 `analyze → develop → review → decide`，后续每轮为 `develop → review → decide`。验收检视在原有的 `decide` 内完成。阻塞仍由 `triage` 在同轮裁决。

Developer 每次收到相同的顶层字段。`round` 和 `objective` 给出轮次与固定目标，`requirements` 是本轮需求，`regression_requirements` 列出历史回归编号，`constraints` 为累计约束。`previous_result` 首次调用为 `null`，后续包含上次报告和工作区位置，阻塞裁决后还包含 `previous_result.triage`。完整需求可查 `public/requirements_registry.json`。被拒绝的意见保留在裁决记录里，Developer 不接收原始检视报告。

Python 控制器负责角色调度、隔离、保存状态、检查交付格式和导出结果。`passed` 必须对每个有效需求（含回归项）提交一条通过记录，引用存在且非空的脚本与当轮证据。正式任务的验收脚本由 Developer 编写和执行。Intake 核查脚本与实测结果，控制器不另行执行项目验收。

### Reviewer 如何独立检视

初审和复审都会加载 [Reviewer](.agents/skills/rsi-reviewer/SKILL.md) 内置的 [independent-code-review](.agents/skills/rsi-reviewer/independent-code-review/SKILL.md)。Reviewer 从 `inbox/request.json` 读取原始目标，比较基线、候选项目和累计补丁，寻找高风险路径和反例。复审时按轮次和编号复核 `accepted_findings` 中历轮采纳的代码意见。Reviewer 通过 `report` 和 `findings` 返回结果。

控制器按白名单准备 Reviewer 快照，不传递 Developer 报告、自测结论、验收脚本、配置、实测证据或包含上轮报告的任务书。项目自身的源码和测试仍完整保留。

部署时请完整复制 `.agents/skills/rsi-reviewer/` 及其子目录。控制器将主规则写入 Reviewer 的指令，并在其只读技能目录中提供专题资料和工具。无需在容器内全局安装该技能，Intake 和 Developer 不会收到它。

### Intake 如何检视验收

即使 Reviewer 没有意见，Intake 也须重新对照原始目标，检查需求是否遗漏、验收断言是否有效、基线和配置是否可比、观测范围与原始证据能否支持结论。可只读复算关键数据。裁决写入当轮 `decision.json`。

- `acceptance_review.objective_covered` 表示需求是否覆盖原始目标，`summary` 说明覆盖范围和缺口。
- `acceptance_review.checks` 对每个有效需求（含回归）恰好记录一次 `id`、`passed` 和 `evidence`。缺证、冲突或不满足条件时标记失败。控制器拒绝漏项、重复或未知编号，原目标未覆盖或任何一项未通过时禁止完成。
- `decisions` 逐条裁决本轮代码意见。将采纳项关联到新需求的 `sources`。Intake 独立发现的验收缺口也能触发返工，使用新需求编号和空 `sources`，无需额外调用 Reviewer。

### Developer 遇到阻塞时

Developer 先自行排查、修复并重测。源码缺少必要能力或拒绝目标配置时，Developer 负责补齐实现，在保留指定配置的前提下验证行为，不能仅删除检查。若确实需要裁决，报告应分别列出已完成的验证、仍能推进的源码或测试工作，以及实际缺少的外部条件，附上失败证据与尝试记录。

**`blocked` 是 Developer 向同一位 Intake 提出的裁决请求。** 控制器保存部分交付并进入 `triage`，此时尚未送审。Intake 在 `summary` 中说明理由，在 `blockers` 中逐项记录类别 `kind`、缺口 `detail`、依据 `evidence` 和下一步 `next_step`，再用 `action` 指明处理方式。

- **`continue`**。只要仍有源码、配置或测试可推进（`implementation`），即使同时缺资源或信息，也要继续。Intake 沿用首次分析的格式追加具体需求，赋予全新编号、可验证的文字条件和空 `sources`，在 `constraints` 中列出必要的新增约束。Developer 沿用当前工作区、本轮原任务和回归项。同一轮可多次发回。
- **`pause`**。只有可推进的工作全部完成，剩余问题都依赖缺失的外部资源（`resource`）或无法推导的必要信息（`information`），才可暂停。Intake 说明需要谁提供什么，`requirements` 和 `constraints` 均为空数组。补足条件后从同一轮的 `develop` 恢复。

## 谁能看到哪些文件

每个角色在独立的 `/work` 中运行，同一任务内按角色复用自己的 Codex 会话。下表是角色视角的路径。

| 路径 | 可见性与用途 |
| --- | --- |
| `public/` | 三方只读无 Git 元数据的 `baseline/`。仅 Intake 和 Developer 另可读 `objective.json`、`requirements_registry.json` 和 `resources.json` |
| `inbox/request.json` | 当前角色只读，控制器为每次调用写入 |
| `inbox/delivery/` | Reviewer 只读 `project/` 和 `candidate.patch`。Intake 在 `triage` 读取部分交付快照，在 `decide` 读取完整交付快照及 `review.json` |
| `memory/`、`outbox/` | 各自私有可写。角色可保存笔记，控制器将角色的结构化回复存入对应 `outbox/` |
| `workspace/project/` | 仅 Developer 可修改项目文件，`.git` 只读。其他角色通过快照检视 |
| `acceptance/scripts/`、`acceptance/configs/`、`experiments/round-NNN/` | Developer 写入验收脚本、配置和本轮证据。交付后仅 Intake 可读对应快照 |
| `/resources`、`/work/jobs/` | 配置资产时仅 Developer 可读资产，wln 模式下还可读本次运行的训练作业 |

角色之间不共享私有笔记、会话和正在修改的工作区。控制器的运行目录包含日志、会话和项目副本，请限制访问，避免向外分发整个目录。Codex CLI 使用启动用户的登录信息，角色隔离不提供独立的登录身份。训练环境为兼容 wln 驱动保留容器内的 root 身份，使用独立挂载、进程、IPC 和网络命名空间并限制系统调用。建议仅在受控环境中运行可信项目，避免挂载无关数据或凭据。

## 查看结果和恢复

首次验证本版分工请新建运行。旧版 Reviewer 会话可能已读取验收材料，恢复旧会话无法消除这些上下文。

将 `RUN` 设为正式运行第一行打印的目录。以下路径随阶段推进生成。若正在裁决阻塞或已经暂停，先查 `blockers/` 中对应轮次最近一次尝试。通过自测后再查 `deliveries/` 中的送审记录。

```sh
RUN=/workspace/rsi-runs/rsi-xxxxxxxx
cat "$RUN/controller/state.json"

# 首轮第一次阻塞的报告和裁决（如有）
cat "$RUN/blockers/round-001/attempt-001/development.json"
cat "$RUN/blockers/round-001/attempt-001/triage.json"

# 首轮通过自测后的交付
ls "$RUN/deliveries/round-001"
cat "$RUN/deliveries/round-001/development.json"
cat "$RUN/deliveries/round-001/review.json"
cat "$RUN/deliveries/round-001/decision.json"
```

| 状态 | 含义和后续动作 |
| --- | --- |
| `ready` / `running` | `stage` 和 `round` 指明当前阶段与轮次。`controller/logs/<调用编号>/events.jsonl` 记录角色执行过程 |
| `paused` | Intake 已裁定暂停，`stage` 为 `develop`。检查最近一次 `triage.json`，补足所需外部条件后恢复同一轮，无需提高轮数上限 |
| `error` | 在 `error` 字段及调用日志中排查原因，恢复时从未完成阶段继续 |
| `round_limit` | Intake 已提出下一轮需求，但总轮数用尽。提高 `--rounds` 后恢复 |
| `completed` | 已导出 `final/`。正式任务以退出码 0 结束，未完成时返回非零 |

恢复时使用原运行目录，不再提供任务文件或仓库。保留原来的执行模式、资产目录和设备顺序。下例分别展示首轮暂停和轮数用尽后的恢复命令，请按状态选用。普通任务省略 `--wln --assets "$ASSETS"`。

```sh
# paused，补足外部条件后继续首轮
python rsi.py --resume "$RUN" --rounds 1 --timeout 14400 --wln --assets "$ASSETS"

# round_limit，将总上限从 1 提高到 3
python rsi.py --resume "$RUN" --rounds 3 --timeout 14400 --wln --assets "$ASSETS"
```

### 实际运行的 Agent 产物文件树

下图以正式运行目录 `$RUN` 为根。每次阻塞裁决完成后有 **3 个 JSON 和 1 个补丁**，每轮送审并裁决后有 **4 个 JSON 和 1 个补丁**。文件数只统计对应目录的顶层文件。项目代码、脚本、配置和实测证据随任务变化，单独存放在子目录中。

```text
$RUN/
├── public/
│   ├── objective.json                原始任务目标
│   ├── requirements_registry.json    Intake 历轮下发的需求和验收条件
│   ├── resources.json                本次可用的运行资源说明
│   └── baseline/                     启动时的项目源码快照
├── agents/<角色>/outbox/
│   └── <调用编号>.json                该角色一次调用的结构化答复
├── controller/
│   ├── state.json                    当前状态、轮次、阶段和错误信息
│   ├── sessions.json                 各角色恢复会话所用的标识
│   ├── logs/<调用编号>/
│   │   ├── request.json              本次发给角色的请求
│   │   ├── events.jsonl              Codex 逐条执行事件
│   │   ├── stderr.log                本次调用的标准错误输出
│   │   └── call/
│   │       ├── schema.json           角色答复需满足的 JSON 格式
│   │       └── answer.json           Codex 返回的原始结构化答复
│   └── jobs/<作业编号>/              启用 wln 训练工具时生成
│       ├── command.json              启动脚本、进程数、参数和超时设置
│       ├── status.json               作业退出状态或错误
│       ├── run.log                   训练进程日志
│       └── output/                   训练脚本写出的指标和其他结果
├── blockers/round-001/attempt-001/   每次阻塞单独留档，裁决后有 4 个顶层文件
│   ├── requirements.json             当次 Developer 收到的任务书
│   ├── development.json              Developer 已完成的工作和阻塞依据
│   ├── triage.json                   Intake 的阻塞分类、行动和追加任务
│   ├── candidate.patch               阻塞时相对初始 HEAD 的累计补丁
│   ├── project/                      阻塞时的部分项目快照
│   ├── acceptance/                   当次脚本和配置快照
│   └── evidence/                     当次已有的实测证据
├── deliveries/round-001/             每轮单独留档，裁决后有 5 个顶层文件
│   ├── requirements.json             本轮需求、回归项、约束和上次结果
│   ├── development.json              Developer 的开发报告与逐项自测记录
│   ├── review.json                   Reviewer 的独立检视报告和代码意见
│   ├── decision.json                 Intake 的验收结论、逐条裁决和下轮要求
│   ├── candidate.patch               送审时相对初始 HEAD 的累计补丁
│   ├── project/                      送审项目快照
│   ├── acceptance/
│   │   ├── scripts/                  Developer 编写的验收脚本
│   │   └── configs/                  验收脚本使用的配置
│   └── evidence/                     Developer 收集的当轮实测证据
└── final/                            任务完成后导出，含 2 个顶层文件
    ├── summary.md                    Intake 最终总结
    ├── accepted.patch                最终接受的累计补丁
    ├── project/                      最终项目快照
    ├── acceptance/                   最终验收脚本和配置
    ├── evidence/                     最后一轮交付的证据
    └── review_history/round-001/     每轮保留送审目录的 4 个 JSON
        └── attempt-001/              每次阻塞另存对应的 3 个 JSON
```

任务完成后，`final/review_history/` 的 JSON 文件数为 **4 × 送审轮数 + 3 × 阻塞裁决次数**。例如，任务在第 3 轮完成，期间有 1 次阻塞裁决，历史目录就有 15 个 JSON。仓库中的案例仅供阅读与复核，未包含恢复运行所需的全部文件。

`development.json` 中的证据路径相对于 Developer 工作目录。查看交付快照时，将 `experiments/round-001/` 前缀替换为同轮的 `evidence/`。完整作业日志保留在 `controller/jobs/`。RSI 不会自动修改源仓库、提交或推送。对于非空补丁，可先在与基线一致的干净仓库中检查能否应用。

```sh
git -C "$REPO" apply --check "$RUN/final/accepted.patch"
```

## 流程测试

```sh
python -m unittest discover -s tests -v
```

单元测试使用模拟角色验证流程和交付约束。实际八卡训练环境请用 `--preflight` 单独验证。
