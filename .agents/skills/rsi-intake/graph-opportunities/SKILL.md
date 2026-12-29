---
name: graph-opportunities
description: RSI Intake 为 HyperParallel GraphCompiler 训练设计具体优化需求。根据真实调用链和 Prof 在融合、分块、通信调度、重算和内存复用之间选择可证伪的方案。
---

# 从执行路径推导性能需求

在 `public/baseline/` 查当前源码。复审时用 `inbox/delivery/project/`、补丁和本轮证据更新判断。以下路径相对 HyperParallel 仓库。路径和能力均需在任务版本重新核实。将仓库的 `.agent/skills/` 作为技术资料，不执行其独立控制器、远程命令或提交操作。

## 建立有依据的候选列表

1. 从训练入口追到已解析配置、模型实际替换、捕图、Pass 顺序和运行时后端。先看 `hyper_parallel/trainer/base.py`、`compile/compiler.py`、`compile/pass_config.py`、`compile/passes/pipeline.py`（后三项相对 `hyper_parallel/`）。区分 YAML、Trainer 向 PassConfig 的投影、显式 Python 配置与最终执行。识别已实现但未开启、已开启未命中、已命中仍有暴露成本和缺少能力四种情况。
2. 核对 `GraphCompiler` 走的联合图，跟踪 `PassPipeline.build` 中重算、FSDP、分桶、overlap、PP、终端编译和捕获的先后与条件。找到源模块、FX 节点、最终执行算子或通信组之间的对应。不能用一个开关证明变换生效。已有实现先测适用性，若目标要求代码改造，配置对照仅用于定位。
3. 对 DSV4.1 先比 `hyper_parallel/compile/examples/dsv41_graph/` 和 `hyper_parallel/models/deepseek_v41/recipe/`。联合图例与 16 专家例可能在层数、宽度、卡数、路由模式、算子和并行计划上不同。以任务的 16 个路由专家为例，核对解析后的总数、每卡本地专家、共享专家与 Top-K，核查 `plan_overrides`、`fix_router`、grouped GEMM、MegaMoE 和实际调用。只在目标要求时使用固定路由。
4. 初次无 Prof，列少量按源码证据排序的候选和区分它们的探针。拿到证据后，按慢 rank 的关键路径可节省毫秒数、可信度、精度和显存风险、工程成本排序。选一个主方案及有触发条件的备选。对同工作量，当前步时 T、相对 MFU 目标 g 至少需要省 `T × g/(1+g)`。累计目标的时间上限为 `T_B0/(1+g_total)`。以暴露区间并集估上限，重叠时间不重复相加。上限不足以越过小轮门槛时换方向或组合紧耦合改动并做消融。

## 从观测选择任务

| 观测和源码入口 | 下发的优化假设 | 证伪与边界 |
|---|---|---|
| 慢卡同一形状反复出现 cast、clamp、逐点激活和中间写回。查 `models/deepseek_v41/deepseek_v41_spec.py`、`components/modules/moe/grouped_experts/grouped_experts.py` | 核对已走的 GMM 和实际 SwiGLU 链。评估有训练反向支持的等价融合或消除重复布局变换 | 按形状核对 kernel 次数、读写量、暴露时长。检查 FP32 裁剪顺序、路由权重位置、空专家、反向和回退路径。相同底层 kernel 不计为新增融合 |
| 大投影、logits 或专家中间张量压高峰值，存在可独立切分的 token 行 | 选安全的 token 轴，比较整块、有限几档 chunk 和尾块。利用逐块消费缩短存活或让块间流水 | 检查 `components/losses/chunked_cross_entropy.py` 的拓扑、移位和归一化限制。当前 TP2 不直接套用 TP1 的 loss 实现。不得改变 TP 来过验收。检查拼接是否重新物化、GEMM 变小和 launch 代价 |
| FSDP gather 临近消费者才开始，或梯度归约拖尾 | 查 `compile/passes/overlap/schedule.py`、`overlap_param_gather.py` 和 `overlap_grad_comm.py`，分别验证预取、提前发起和延后 wait。先测已有独立开关与 `max_in_flight_gb` | 量化首个消费者前的暴露时长、在途字节和峰值，保留别名写依赖与组内顺序。众多短 collective 再查 `passes/bucketing/` 的兼容条件及是否实际成桶，勿假设 Python 配置均可从 YAML 设置 |
| EP dispatch/combine 与共享专家串行，或少数 rank 明显迟到 | 追 `_routed_and_shared_forward`、`ep_routed_forward` 与 `distributed/expert_parallel/experts.py`。先区分负载倾斜与真实通信，再试共享专家掩盖 A2A 或按块流水 | 检查异步入口是否支持当前图、真实动态 split、零接收、token 顺序、反向通信和辅助损失。不可靠平衡替换真实路由提速 |
| 重算和重新 gather 在慢卡反向重复，与缓存高峰错开 | 查 `compile/passes/activation_checkpoint.py` 和 FSDP 变换。若策略允许，选择单位显存节省时间最多的激活保留，或缩短预取存活 | 验证实际重算次数、随机状态、梯度、活跃集合与最坏 rank 峰值。若固定 full AC，保留策略，仅消除多余工作 |
| 设备空闲但没有明显暴露通信 | 查 Host 下发、数据准备、隐式同步、动态形状重编译、重复捕获及优化器时间 | 区分一次性首捕与每步开销，验证 graph 数、同步点和回放命中。不得通过去掉优化器或缩短数据路径改变计时范围 |

## 写给 Developer 的文字需求

`description` 写出“父版本、证据位置或待证假设、具体源码路径与符号、触发条件、拟改变的机制、允许范围”。`acceptance_criteria` 覆盖正向命中、反例、机制指标、完整训练收益、精度和资源约束。附上否定主假设后改测什么及选择依据。阶段 ID 固定父版本，具体实现允许随证据更换。不要把三种优化都列为必做项。

例如目标是 DSV4.1 裁剪网络 16 专家、整网相对 MFU 提升 10%。可先下发以下条件式需求，编号仅作示例。

> **PERF-01**　保持已核实的 16 专家联合图负载。比较最慢 rank 的 FSDP 参数等待、EP A2A 暴露和专家逐点链。若参数等待占首位且存在独立计算窗口，定位 `FsdpOverlapPass.run` 到首个真实消费者，在显存预算内改进 gather 调度。若已充分掩盖，记录反证，改测最有潜力的专家算子融合或 EP 调度。
>
> **验收**　给出同形状前后图、关键时间线和反向正确性。主路径若为预取，给出 launch、wait、首个消费者、暴露时间及在途峰值，验证预算不足时的退化路径。若转向，提供对应的命中和边界证据。无 Prof 配对实测相对 B0 提升至少 0.5% 且超过噪声，报告相对 B0 的累计结果和距 10% 的差距。下一轮由 Intake 按新瓶颈下发。

可按需查 `.agent/skills/mfu-riser/references/planner.md` 与 `perf-playbook/references/` 中的 `training-rsi.md`、`fusion-methodology.md`、`hierarchical-performance-diagnosis.md`。先验证它们与当前仓库、硬件及任务的适用性。
