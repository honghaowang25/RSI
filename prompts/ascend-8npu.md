# Ascend 八卡 NPU 补充版

先复制[通用版](general.md)并填写开发需求，再将下面的代码块追加到同一条消息，填写环境信息后一起发送。已在目标主机或容器中时，相应字段可填“当前环境”。

```text
六、Ascend 八卡补充要求

本次任务需要真实八卡 Ascend NPU 验收。以下内容用于环境准备和运行控制，不写入 task.json。下列目标仓库和开发基线优先于通用版的当前仓库和 HEAD。

- SSH 主机：【填写主机别名或当前环境】
- Docker 容器：【填写容器名或当前环境】
- 工作目录：【填写绝对路径】
- Python 环境：【填写解释器路径或自动检测】
- CANN 环境：【填写安装路径或自动检测】
- 训练资产目录：【填写绝对路径】
- 目标仓库：【填写仓库地址或本地路径】
- 开发基线：【填写分支或提交 SHA】

1. 在指定容器内独立部署最新 RSI，按指定基线准备干净的本地目标仓库，记录实际提交 SHA。检查 PyTorch、torch_npu、CANN、HCCL、设备权限和资源占用。
2. 按实际分配顺序设置 ASCEND_RT_VISIBLE_DEVICES，确认八张设备可用，不抢占其他用户设备。无法确认分配时暂停并报告。
3. 设置 REPO 为本地目标仓库，ASSETS 为只读训练资产目录，RUNS 为全新运行记录根目录。使用绝对路径。ASSETS 和 RUNS 均须为 /tmp 之外的独立真实目录，不能互相包含。
4. 在与正式运行相同的环境和角色配置下先做诊断，诊断通过后执行八卡预检。

rsi --doctor --backend ascend --repo "$REPO" --assets "$ASSETS" --runs "$RUNS"
rsi --preflight --backend ascend --assets "$ASSETS" --runs "$RUNS" --timeout 3600

5. 核对本次预检的八个 rank、HCCL、前向、反向和参数更新，确认进程正常退出并生成有效的 probe-*/verified.json，才执行下方命令启动一次正式任务。预检失败时仅修复基础设施并重新执行原生预检，不得跳过或修改预检。

rsi task.json --backend ascend --repo "$REPO" --assets "$ASSETS" --runs "$RUNS" --rounds 10 --timeout 43200

6. 正式任务使用与预检相同的设备顺序。全部项目训练、Profiling、性能分析和验收均由 Developer 自主完成，外层 Codex 不得代为编写或执行验收脚本。
7. 最终基于真实训练证据汇报结果，明确区分实测通过、实测失败和缺少证据的项目。
```
