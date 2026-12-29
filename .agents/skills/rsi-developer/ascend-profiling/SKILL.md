---
name: ascend-profiling
description: RSI Developer 在 Ascend 训练优化中自主采集稳定窗口的 Prof、解析多 rank 时间线、定位图与 MoE 的暴露瓶颈，并用前后对照验证机制。
---

# 用实际运行解释时间花在哪里

## 采集

1. 用无 Prof 的同一负载先确认步时、最慢 rank、首次编译和稳定窗口。查看 `/work/public/resources.json`、目标项目的 `hyper_parallel/trainer/config/{trainer,training}.py` 与 `callbacks/profiler_callback.py`，核对当前配置层级、调用方和输出目录。版本不同以源码和解析日志为准。记下 CANN、torch_npu、芯片、拓扑、设备可见顺序、代码摘要、运行参数和原始输出位置。
2. `--wln` 下自己编写 `/work/acceptance/scripts/train.py`，配置放 `acceptance/configs/`。从 `/work` 以 `python /npu.py --ranks 8 --timeout 1800 train.py` 的形式启动已获分配的八卡任务。工具从 `acceptance/scripts/` 解析入口，只传实际文件名。B0 才加 `--baseline`。训练内读 `/project`、`/resources`、`/acceptance`，输出到 `/output`。不在普通 shell 启动 NPU，不在工具内套第二个 torchrun、独立采集 launcher 或另一个优化框架。
3. 首选 Trainer 原生 `ProfilerCallback`。下面是当前版本的诊断示例，先选建图、缓存和通信初始化结束后的窗口。`start_step` 至 `stop_step` 是闭区间，`warmup_steps < start_step`。按完整优化器更新推进，至少采两个连续稳态步。首捕若是目标则单独采集。按实际 rank 和容量控制输出。

```yaml
profiler:
  enable: true
  start_step: 8
  stop_step: 10
  warmup_steps: 2
  rank_ids: null
  level: 1
  output_path: /output
  memory: false
  with_stack: false
  analysis: {enable: true, async_mode: false}
```

此接口 `rank_ids: null` 表示全 rank。不要照抄旧示例的 `profiling.enabled` 或 `end_step`。原生回调已经执行 `profiler.step()`。只在无原生接线的自编入口使用 `torch_npu.profiler` 或项目 `.agent/skills/profiling/scripts/prof_hook.py`，每次完整更新后推进一次，确保每个 rank 使用独立目录并正常停止、完成解析。需要调用栈、输入形状、内存事件或计数器时另开短诊断，避免污染前后对照。仅采部分 rank 时说明覆盖边界，不能直接推断全局最慢卡。

## 核实验收材料

从 `/work/jobs/<编号>/` 读取 `command.json`、`status.json`、`run.log` 和 `output/profile/rank_<r>/`。先确认作业结束。逐个 rank 识别实际导出格式，检查 `*_ascend_pt/ASCEND_PROFILER_OUTPUT/` 下的 `analyse.done`、`step_trace_time.csv`、`kernel_details.csv`、`operator_details.csv`、`communication.json` 和 `trace_view.json` 或等价 DB。核对实际步号、行数、时间单位、时钟来源和文件完整性。缺失的维度标为未知，补采或修复解析，不能填零。

在 Developer 的普通 shell 可离线解析本轮作业。例如从 `/work`，变量替换为真实目录和本轮新建的证据子目录。

```sh
python workspace/project/.agent/skills/profiling/scripts/breakdown.py \
  --prof-dir "$JOB/output/profile" --out "$EVIDENCE/profile.html" --json "$EVIDENCE/profile.json"
```

先核对脚本版本及 `--help`。检查 JSON 中每个 rank 及实际执行的校验项，退出码为零、HTML 首张卡或只有完成标记都不够。若脚本缺失或格式不兼容，在验收区自行解析原始表。按需查同目录上级的 `references/output-files.md`、`references/breakdown-dimensions.md`。`.agent/skills/ascend-profiling-timeline/scripts/render_combined_report.py` 可渲染单 rank 的指定区间。不同设备时钟未经校准不可直接拼接。

## 从慢卡沿时间线回溯

| 观察层 | 要计算或核对的内容 | 容易产生的误判 |
|---|---|---|
| 步与阶段 | 逐 rank、逐步对照 `Stage ≈ Computing + Communication(Not Overlapped) + Free`。分前向、反向、优化器、数据等待和 Host 下发 | 优化器已在计算中。总通信和已掩盖部分不能再相加。Profiler Stage 不替代端到端计时 |
| 通信 | 分组统计 AG、RS、AR、A2A 的次数、字节、发起、等待、完成、首个消费者和暴露时间。对齐同一 collective 的各 rank 到达偏差 | HCCL 的 AI CPU 发起 kernel 不代表算子回退。等待长也可能来自另一张卡计算迟到。分组不明时不可直接归到 TP、EP 或 FSDP |
| 计算 | 按 op、shape、dtype、layout、方向聚合次数和耗时，检查 GMM、拷贝、cast、逐点链、重算、回退。关联 FX 节点、调用栈和实际 kernel | 跨流并行时间取区间并集。同名算子可能形状不同。MAC/Vector 活动率、HFU 和模型 MFU 含义不同 |
| 空隙 | 对照同一步 Host、Runtime、设备 stream 和同步点，区分取数、Host 发射、过早 wait、分配重试、断图和重新捕获 | 只有 Free 值不能断定 CPU 瓶颈。仅有时间重叠不能证明没有依赖或带宽竞争 |
| MoE | 按层、步、EP 组核对路由、每专家 token、max/mean、空专家、padding、丢弃、dispatch/combine 的 split 和字节、GMM 形状及慢 rank | 先查真实接线。`.agent/skills/moe-profiler/scripts/extract_moe_facts.py` 可提取已有事实，缺字段须补探针。固定路由诊断不能冒充原始训练 |

未校时就按步号、通信组、collective 序号、类型和数据量关联各卡，比较本地等待与前序计算。将跨卡绝对到达时差标为未知。若条目无法一一对应，先补事件标记再诊断。

向 Intake 提交按关键路径可节省时间排序的短表。每项写出 rank、步、层、源码符号、时间区间与单位、可消除毫秒上限、支持与反驳的证据、下一实验。选主假设做一次最小干预，保留前后相同窗口和必要原始行，复查瓶颈是否转移。大 trace 保留在作业目录，摘取可复核的时间片、来源、行号和摘要至当轮证据。**所有正式 MFU 数据来自另起的无 Prof 作业。**
