# Qwen3-4B 的 SFT 配置与使用

2026-11-28：用户已授权启动SFT，并明确同意使用 `api.deepseek.com` 的 `deepseek-flash` 采集train 200条、val 50条公开/合成任务教师轨迹。正式3轮训练已于07:42完成，168/168步，最佳权重为checkpoint-168；SFT的val50实际Agent评测已于13:40完成。未运行正式留出测试。

## 训练完成与效果检查

完整50题结果：历史基模19/50（38%），SFT 43/50（86%），提升48个百分点；字段匹配率50.09%→91.98%，工具调用成功率66.16%→99.49%。单订单19/28→26/28，批量0/22→17/22；新增正确24题、退化0题。以下前5题记录保留为早期诊断，最终成绩以[完整对照报告](../artifacts/sft_eval_val50_20261128_run1/comparison.md)为准。验证集参与选模，这不是独立留出测试成绩。

训练平均loss为0.221826，验证助手token loss逐轮为 **0.170570 → 0.116673 → 0.111526**，第一轮至第三轮下降约34.6%。最佳适配器与checkpoint-168的safetensors文件SHA256一致，且与checkpoint-112不同；LoRA相对初值的最大权重变化约0.009798。以上确认训练、选模和导出有效，但token loss不是实际对账正确率。

![训练及验证loss曲线](../artifacts/sft_qwen3_4b_20261128_run1/training_curve.png)

实际Agent评测目录为 `artifacts/sft_eval_val50_20261128_run1/`，使用同一50道验证题、NF4/BF16、16384上下文、每轮2048输出token、12次决策、48次工具调用、60步及1000秒单题预算。与历史基模对照前，已核对提示、工具、评分器、任务清单、规则和全部50个环境快照哈希一致；适配层的变更为加载LoRA和记录其元数据，基模推理路径未改。

[完整逐题对照报告](../artifacts/sft_eval_val50_20261128_run1/comparison.md)及其[JSON数据](../artifacts/sft_eval_val50_20261128_run1/comparison.json)已归档。阶段性对照只使用两组均已完成的相同题目；完整历史基模结果为19/50（38%），不能拿SFT少数题结果直接与38%计算总体提升。此验证集参与过checkpoint选择，完整val50结果仍不能代替正式独立留出测试。

用户选择先查看[原顺序前5题快速对照](../artifacts/sft_eval_val50_20261128_run1/comparison_first5.md)，现已完成完整50题评测。这5题固定为3个单订单、2个批量任务，基模同题正确2/5；不根据SFT结果挑题。首题SFT的结构化方案正确，7次工具调用全部成功，但文字报告声称进行了按原交易号的退款查询，日志实际只记录按订单号查询，详见[叙述抽查记录](../artifacts/sft_eval_val50_20261128_run1/narrative_review.json)。该问题不改变既有结构化评分规则，但说明loss和结构化正确率不能覆盖全部报告质量。

前5题快速对照已完成：

| 指标 | 同题历史基模 | SFT |
| --- | ---: | ---: |
| 整题正确 | 2/5（40%） | 3/5（60%） |
| 字段匹配 | 31/109（28.44%） | 83/109（76.15%） |
| 工具接口成功 | 19/35（54.29%） | 60/60（100%） |
| 单订单正确 | 2/3 | 2/3 |
| 批量正确 | 0/2 | 1/2 |

新增正确1题，无退化，整题正确率提升20个百分点。接口成功只表示回执ok=true，业务核验valid=false也会计入接口成功，因此100%不代表所有业务方案都正确。样本仅5个验证任务，不能代表完整val50或独立留出集效果。

另一个失败样本是第5题：首次工具核验的方案合法，随后最终JSON把pending退款从refund_ids移到了不允许的pending_refund_ids字段；收到反馈后仍重复该字段，12轮决策耗尽。详见[字段与修正过程诊断](../artifacts/sft_eval_val50_20261128_run1/fifth_task_diagnostic.json)。这轮评测保持原有计分，不调整schema、预算或提示来改变成绩。

第2题SFT的14次工具调用全部成功，核验后的三订单完整方案与独立参考答案完全一致，但后续生成耗尽1000秒预算，按既定主指标仍计失败。[超时前方案诊断](../artifacts/sft_eval_val50_20261128_run1/timeout_plan_diagnostic.json)属于辅助分析，不替代主成绩。该题基模此前有6次把merchant_reference当transaction_id使用的错误，SFT轨迹未重现，见[标识类型诊断](../artifacts/sft_eval_val50_20261128_run1/id_confusion_diagnostic.json)。这说明参数使用有改善，端到端按时交付仍有问题。

首次通过的一步验证位于 `artifacts/sft_smoke_frozen_bf16_20261128/`：训练样本8289 tokens，验证样本9281 tokens，train loss 0.560619、eval loss 0.680697，LoRA最大权重变化约1e-4，峰值已分配显存7706.35 MiB，训练及轮末验证共27.44秒。这只验证参数更新、保存和损失流程，不代表正式训练完成或Agent正确率提高。更长样本仍需验证。

后续 `artifacts/sft_smoke_long_20261128/` 通过10804-token训练及10227-token验证：train loss 0.712027，eval loss 0.507512，峰值7581.57 MiB，训练及轮末验证33.74秒。该适配器已通过原 `LocalQwenBackend` 实际加载，元数据为 `profile=sft`，释放后本进程已分配显存为0；未据此运行或宣称完整Agent效果。两次smoke使用不同样本，loss不能直接作改进对照。

## 本次正式训练归档

- 运行目录：`artifacts/sft_qwen3_4b_20261128_run1/`。
- 实时状态：[training_status.json](../artifacts/sft_qwen3_4b_20261128_run1/training_status.json)，每个optimizer step更新；读取 `phase`、`global_step`、`total_steps` 和 `training_complete` 判断进度。
- 每步指标：[training_log.jsonl](../artifacts/sft_qwen3_4b_20261128_run1/training_log.jsonl)。控制台日志位于 `artifacts/sft_logs_20261128_run1/train.stdout.log` 和 `train.stderr.log`。
- 训练数据：160个不同任务，886条助手决策样本；其中单订单95个、多订单批量65个。最长10804 tokens，监督344525个tokens。
- 验证数据：39个不同任务，216条样本；单订单23个、多订单批量16个。最长10227 tokens，监督83940个tokens。train/val任务无交集，test未读取或参与训练。
- 原始采集为train 200、val 50。训练集剔除40条轨迹（28条业务核验曾失败、8条工具调用失败、4条独立参考不匹配）；验证集剔除11条（6条业务核验失败、5条工具失败）。严格筛选会改变场景分布，不能把教师采集通过率当作学生模型效果。
- 正式配置：`configs/sft_qwen3_4b.json`，长度12288，3轮，batch 1、梯度累积16、LoRA rank 8、学习率1e-4，共计划168个optimizer steps。每轮验证并选最低验证loss；最终最佳适配器已写入本机运行目录的 `adapter/`，不上传GitHub。训练中Windows进程临时保持系统唤醒。
- [同任务失败与正确教师样本示例](../artifacts/sft_qwen3_4b_20261128_run1/correction_example.json)：任务 `004498f4b987f7c1cc9c26a813678d7a` 的历史Qwen基模结果不匹配参考，独立生成的教师轨迹核验正确，其第5步 `validate_reconciliation` 动作及真实执行回执已对齐至正式训练文件中的样本哈希。历史基模提示/运行时不同，且教师模型不同；此示例展示数据纠正链路，不是SFT效果对照。

评测报告、完整评测轨迹、训练指标、loss曲线、来源哈希及源码快照已归档到GitHub。基模、LoRA适配器、checkpoint、优化器状态及训练数据仍只保存在本机并被Git忽略。正式训练现已完成；smoke适配器和token loss仍不能替代实际Agent正确率。

本实现对应项目 README 的阶段五：教师在真实八工具环境执行任务，离线重放工具并独立评分，按 Qwen 官方模板生成助手决策样本，再执行 NF4 QLoRA。现有 `datasets/prepared` 是任务和环境，不能直接当作 SFT 轨迹；历史验证集轨迹不能移入训练集，旧版提示/schema 的轨迹也会被拒绝。

## 环境

在 `End_project` 目录使用 PowerShell。Python 3.11 64 位，CUDA PyTorch 2.5.0+cu118、Transformers 4.55.4、Accelerate 1.10.1、bitsandbytes 0.47.0、PEFT 0.17.1、NumPy 1.24.4。使用 Transformers Trainer 和 PEFT，不依赖 TRL 或 datasets。

本机 `.venv-sft` 使用 `--system-site-packages` 复用父级 Conda 的 CUDA PyTorch；训练依赖装在新环境自己的目录。原 `.venv-gpu` 不作依赖升级。该环境不是完全隔离的可移植副本，复现时应保留依赖快照；新机器优先用干净环境。

本机安装后 `pip check` 无冲突，torch/Transformers/PEFT/Trainer 等导入检查通过，131项单元测试通过（含助手loss与完整因果loss的数值、梯度和梯度累积等价性检查）。`requirements-sft.lock.txt` 固定本次SFT依赖及其依赖闭包，配置脚本通过constraints使用这些版本。

```powershell
# 新电脑：创建干净Python 3.11环境，安装CUDA torch和SFT依赖。
& .\scripts\setup_sft_env.ps1

# 已有可用CUDA Python时，可选择复用其父级包。
& .\scripts\setup_sft_env.ps1 -CudaPython '.\.venv-gpu\Scripts\python.exe'

# 只检查依赖，不执行训练或推理。
& .\.venv-sft\Scripts\python.exe -X utf8 -m pip check
```

`.venv-sft`、SFT 数据和模型权重已加入 Git 忽略；指定评测结果与不含权重的训练记录允许上传；模型仍复用 `models/Qwen3-4B-Instruct-2507`，不重复下载。环境配置脚本只安装依赖，不自动启动下列流程。

## 默认配置

`configs/sft_qwen3_4b.json` 中路径相对 `End_project` 解析，不依赖启动目录。

| 参数 | 默认值 |
| --- | --- |
| 量化 | NF4 4bit，double quantization，BF16计算 |
| LoRA | rank 8，alpha 16，dropout 0.05，q_proj/v_proj |
| batch / 梯度累积 | 1 / 16 |
| 梯度检查点 | 开启，use_reentrant=False |
| 学习率 / 训练轮数 | 1e-4 / 3 |
| scheduler / warmup | cosine / 0.03 |
| 长度 | 12288 tokens（本轮按真实轨迹长度更新），超长直接拒绝，不截断 |
| 优化器 | adamw_torch，仅更新LoRA参数 |
| 训练任务下限 | 150个不同任务，不能以决策样本条数替代 |
| checkpoint选择 | 每轮验证，保留验证助手token loss最低的权重 |
| 随机种子 | 20261128 |

RTX 4060 Laptop 的8GB显存已通过上述8289-token训练验证，完整采集数据的最大长度仍须检查。完整工具schema和后期回执会超过4096 tokens；一条任务拆成多个“完整历史 → 当前助手动作”样本，拆分不缩短该动作依赖的历史。正式运行应按完整数据最大长度设置，不能通过截掉schema、工具回执或目标动作解决超长问题。

训练实现保留所有输入，仅为下一token标签受监督的位置生成词表logits，交叉熵按128个位置分块并重算中间值，降低大词表开销。固定基座浮点参数恢复原始BF16，LoRA参数保持FP32；Qwen RMSNorm内部仍用FP32计算方差。开启融合cuDNN注意力并禁用普通math回退，避免长序列分配二次方大小的注意力矩阵。验证使用混合精度，避免将整个4bit模型强制转换dtype。先前失败及被停止的探测目录保留用于排查，不计为成功训练。

## 运行步骤

### 1. 采集教师轨迹

教师采集会调用外部API并产生相应费用。入口默认读取当前进程的 `OPENAI_API_KEY`、`OPENAI_BASE_URL`、`MODEL_NAME`，也支持显式 `--env-file .env`；只读这三个字段，不输出密钥。可用 `--workers 1` 至 `4` 并行独立任务，`--offset` 跳过已采集的有序前缀。也可使用现有真实模型入口采集，转换器不接受规则演示和scripted mock。

```powershell
# 默认分别采集全部200个训练任务、50个验证任务；每题重置环境。
& .\.venv-sft\Scripts\python.exe -X utf8 scripts/collect_sft_traces.py --split train --output-dir artifacts/sft_teacher_train
& .\.venv-sft\Scripts\python.exe -X utf8 scripts/collect_sft_traces.py --split val --output-dir artifacts/sft_teacher_val

# 显式读取本地API配置，并行采集；不把密钥放在命令行。
& .\.venv-sft\Scripts\python.exe -X utf8 scripts/collect_sft_traces.py --env-file .env --split train --workers 3 --output-dir artifacts/sft_teacher_train_new
```

每题结束即保存 `traces.json`；`collection_status.json` 记录处理进度。退出码1可能表示有失败题，应查逐题结果。200条采集不保证有150个合格训练任务；需要补采/纠正并保留来源，不能把不合格轨迹凑入训练。当前入口不支持中断续跑，重采使用新目录，转换时按任务去重。

### 2. 核验并转换

```powershell
& .\.venv-sft\Scripts\python.exe -X utf8 scripts/prepare_sft_data.py --split train --traces artifacts/sft_teacher_train/traces.json --output datasets/sft/train.jsonl
& .\.venv-sft\Scripts\python.exe -X utf8 scripts/prepare_sft_data.py --split val --traces artifacts/sft_teacher_val/traces.json --output datasets/sft/val.jsonl
```

转换器按原模型消息重新走 Agent，每个决策检查提示、schema和历史，重新执行工具并逐项比对原始回执，再与隐藏参考答案独立比较结构化方案。失败调用、业务核验失败、未完成、伪造回执、旧版协议、错误分配及重复任务会被拒绝。`*.manifest.json` 保留接受/拒绝任务及原因、源轨迹哈希、源码哈希和数据哈希。没有合格数据时只生成拒绝报告，退出1，不生成空训练文件。

隐藏参考答案只用于运行后的核验，不写入训练消息；train和val分别转换，禁止test，训练前再次检查任务无交集。中文报告、证据表述、复核理由及缺失字段说明不由现有参考评分器完整评分，因此入训前仍需人工审阅；自动通过不等于这些文本均正确。

转换器采用严格正例策略：整条轨迹含失败动作时拒收，不把错误调用作为正例。若做“失败 → 纠正 → 核验 → 样本”展示，应另外保留原失败轨迹，重新采集纠正后的真实执行轨迹并通过转换；本次已采集并归档实际纠正案例，见上文 `correction_example.json`。

### 3. 长度检查与训练

```powershell
# 仅显示解析后的配置，不加载数据、tokenizer或模型。
& .\.venv-sft\Scripts\python.exe -X utf8 scripts/train_sft.py --inspect-config

# 使用本地tokenizer检查数据及长度；不加载模型、不占用训练显存。
& .\.venv-sft\Scripts\python.exe -X utf8 scripts/train_sft.py --check-data

# 数据充足、长度通过后的一步真实训练验证。会更新参数，并在验证集上计算loss。
& .\.venv-sft\Scripts\python.exe -X utf8 scripts/train_sft.py --max-steps 1 --output-dir artifacts/sft_smoke

# 对完整数据中最长的训练/验证样本做一步压力验证。
& .\.venv-sft\Scripts\python.exe -X utf8 scripts/train_sft.py --max-steps 1 --smoke-longest --output-dir artifacts/sft_smoke_longest

# 正式SFT：另用新目录，避免覆盖已有checkpoint。
& .\.venv-sft\Scripts\python.exe -X utf8 scripts/train_sft.py --output-dir artifacts/sft_qwen3_4b
```

若仅为少量已核验数据做硬件探测，可显式使用 `--min-train-tasks 1 --max-steps 1`，该结果不能称为完成正式课程 SFT。`--max-length 6144` 等覆盖值应先做长度和显存验证；本次没有验证这些长度在8GB显卡上的可行性。

训练前先编码全部样本，任何超长样本会在模型加载前报出任务、步数、所需长度。用户、历史助手消息和工具回执的 labels 全为-100，只监督当前助手调用/回答及结束标记，padding也不参与loss。未加入序列packing，避免跨任务上下文串联。

训练输出包括 `training_manifest.json`（模型全部权重/tokenizer哈希、配置、依赖、种子、数据清单和源码哈希）、`source_snapshot/`、`requirements.freeze.txt`、每步更新的 `training_status.json`、`training_log.jsonl`、Trainer日志及checkpoint、`metrics.json` 和最佳模型的 `adapter/`。每个checkpoint也保存训练manifest。本版本使用新目录训练；没有实现完整optimizer状态的断点恢复。选模依据是验证loss，不是验证任务的Agent整题正确率，也不能据此宣称达到80%。

### 4. 在原Agent加载LoRA

```powershell
# 同一环境、任务、提示、工具和推理预算，只在第二条命令加载适配器。
& .\.venv-sft\Scripts\python.exe -X utf8 scripts/run_local_qwen.py --split val --limit 5 --output-dir artifacts/sft_compare_base
& .\.venv-sft\Scripts\python.exe -X utf8 scripts/run_local_qwen.py --split val --limit 5 --adapter-dir artifacts/sft_qwen3_4b/adapter --output-dir artifacts/sft_compare_tuned
```

加载适配器时先核对训练基座及tokenizer哈希，元数据记录base/sft、适配器哈希和训练用途。续跑拒绝混用不同适配器或同路径被替换的权重。此入口仍仅开放train/val；正式360条留出对照需要后续单独冻结和验收，本次没有运行留出集，也未把它用于调参。

实现依据：[PEFT 0.17量化训练文档](https://huggingface.co/docs/peft/v0.17.0/en/developer_guides/quantization)、[Transformers 4.55.4 Trainer](https://huggingface.co/docs/transformers/v4.55.4/en/main_classes/trainer)。具体依赖组合仍以本机安装检查及后续获准的真实训练验证为准。
