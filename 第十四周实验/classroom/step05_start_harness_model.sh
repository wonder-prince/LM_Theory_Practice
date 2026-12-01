#!/usr/bin/env bash
# 教学说明：本脚本只为第十四周 Harness 对话启动低并发、较长上下文的模型服务。
# 第十周原有启动参数保持不变；结束本实验后仍可按第十周指导书恢复原服务。

set -euo pipefail

# 1. 根据脚本位置找到“项目工作坊”，继续复用第十周已经验证的模型与LoRA路径。
SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
WORKSHOP_DIR=$(cd "$SCRIPT_DIR/../.." && pwd)
WEEK10_CLASSROOM="$WORKSHOP_DIR/第十周实验/classroom"

# 2. 优先使用当前已激活环境；未激活时自动寻找第十周已经创建的vllm-course环境。
if [[ -n "${VIRTUAL_ENV:-}" && -x "$VIRTUAL_ENV/bin/python" ]]; then
  PYTHON_BIN="$VIRTUAL_ENV/bin/python"
elif command -v python >/dev/null 2>&1; then
  PYTHON_BIN=$(command -v python)
elif [[ -x "$HOME/.venvs/vllm-course/bin/python" ]]; then
  PYTHON_BIN="$HOME/.venvs/vllm-course/bin/python"
else
  echo "未找到Python环境，请先创建或激活第十周的vllm-course环境。" >&2
  exit 1
fi

VLLM_BIN="$(dirname "$PYTHON_BIN")/vllm"
MODEL_DIR=$(PYTHONPATH="$WEEK10_CLASSROOM" "$PYTHON_BIN" -s -c \
  "from course_paths import MODEL_DIR; print(MODEL_DIR)")
ADAPTER_DIR=$(PYTHONPATH="$WEEK10_CLASSROOM" "$PYTHON_BIN" -s -c \
  "from course_paths import ADAPTER_DIR; print(ADAPTER_DIR)")

# 3. 启动前检查路径与命令，避免把路径问题误判为显存或上下文问题。
[[ -x "$VLLM_BIN" ]] || {
  echo "当前Python环境中未找到vllm命令：$VLLM_BIN" >&2
  exit 1
}
[[ -d "$MODEL_DIR" ]] || {
  echo "基础模型目录不存在：$MODEL_DIR" >&2
  exit 1
}
[[ -d "$ADAPTER_DIR" ]] || {
  echo "LoRA目录不存在：$ADAPTER_DIR" >&2
  exit 1
}

# 4. 上下文从1024提高到8192，同时把并发从4降为1。
# 本实验只服务一个Harness会话，通过单并发避免多个长请求同时占用显存，
# 适合单个学生在Harness极简模式中完成普通对话，不用于并发压力测试。
export VLLM_USE_V1=0
echo "Harness model profile:"
echo "  python=$PYTHON_BIN"
echo "  model=learning-companion"
echo "  max_model_len=8192"
echo "  max_num_seqs=1"
echo "  port=8000"

VLLM_ARGS=(
  --served-model-name qwen05b-base
  --quantization bitsandbytes
  --load-format bitsandbytes
  --dtype half
  --enable-lora
  --max-lora-rank 16
  --lora-modules "learning-companion=$ADAPTER_DIR"
  --enable-auto-tool-choice
  --tool-call-parser hermes
  --max-model-len 8192
  --gpu-memory-utilization 0.75
  --max-num-seqs 1
  --max-num-batched-tokens 8192
  --swap-space 0
  --enforce-eager
  --disable-custom-all-reduce
  --host 0.0.0.0
  --port 8000
)

# 5. 使用exec保持退出信号可直接交给vLLM；终端关闭或按Ctrl+C时服务随之结束。
exec "$VLLM_BIN" serve "$MODEL_DIR" "${VLLM_ARGS[@]}"
