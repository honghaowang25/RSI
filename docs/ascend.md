# Ascend 训练工具与性能任务

[返回快速启动](../README.md#ascend-八卡训练)

## Developer 如何使用 NPU

普通角色 shell 不直接挂载 NPU。启用 `--backend ascend` 后，只有 Developer 能把自编脚本放在 `/work/acceptance/scripts/`，从自己的 `/work` 发起以下类型的调用。这里的文件名仅为示例。

```sh
python /npu.py --ranks 8 --timeout 1800 train.py
python /npu.py --baseline --ranks 8 --timeout 1800 train.py
```

默认用本轮代码，`--baseline` 切换到原始基线。`--ranks` 支持 1、2、4、8 个本机分布式进程，0 表示直接运行 Python 并保留八卡可见。脚本参数放在文件名之后。单次作业超时为 1 至 7200 秒，默认 1800 秒。

训练进程在单独的命名空间中运行，仅启用本机回环网络。`/project`（工作目录）、`/acceptance`、`/resources` 和 `/jobs` 只读。持久输出写入 `/output`（`$RSI_OUTPUT`），临时文件写入 `/tmp`。Developer 可从 `/work/jobs/<作业编号>/` 读取命令、退出状态、日志和输出，再挑选必要证据放进当轮实验目录。分卡占用检查在进入训练环境前执行。训练环境内可能无法调用 `npu-smi info`，可用框架内的逐卡峰值统计等接口记录资源用量。作业退出码仅表示进程执行结果。

## 训练性能优化示例

在 `requirement` 中写明目标网络、比较基线、整网目标和每轮接受阈值即可。[DSV4.1 性能案例](../examples/dsv41-mfu/README.md)展示三个角色如何处理训练中断、复核收益、修复回归并完成九轮验收。案例保留逐次调用的输入输出、八轮配对测量和最终复核记录。

- Leader 用[性能需求与裁决](../.agents/skills/rsi-leader/performance-planning/SKILL.md)明确比较口径，结合[计算图与 Prof 分析](../.agents/skills/rsi-leader/graph-opportunities/SKILL.md)给出可验证的阶段需求。
- Developer 按[性能实验与实现](../.agents/skills/rsi-developer/training-optimization/SKILL.md)开展对照实验，按需使用 [Ascend Prof 采集与分析](../.agents/skills/rsi-developer/ascend-profiling/SKILL.md)和[显存诊断与优化](../.agents/skills/rsi-developer/memory-optimization/SKILL.md)。
