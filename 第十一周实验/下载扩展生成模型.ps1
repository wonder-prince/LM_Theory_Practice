$ErrorActionPreference = "Stop"
$ProjectDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$PythonCommand = Get-Command python -ErrorAction Stop
$Python = $PythonCommand.Source
$ImageModelDir = Join-Path $ProjectDir "models\Janus-Pro-1B"
$VoiceModelDir = Join-Path $ProjectDir "models\piper"
$JanusSourceDir = Join-Path $ProjectDir "classroom\vendor\Janus-main"

# 必须在已经激活 llm-course 的当前 PowerShell 中用 & 直接运行本脚本。
# 不要再用 powershell -File 启动子进程，否则 Conda 配置可能把子进程重置到 base 环境。
if (-not $env:CONDA_PREFIX) { throw "Activate llm-course, then run in this terminal: & .\下载扩展生成模型.ps1" }
$EnvironmentName = Split-Path -Leaf $env:CONDA_PREFIX
if ($EnvironmentName -ne "llm-course") { throw "Current Conda environment is '$EnvironmentName'. Activate llm-course and run this script directly with &: & .\下载扩展生成模型.ps1" }

Push-Location $ProjectDir
try {
    Write-Host "[1/4] Install local Janus and Piper dependencies" -ForegroundColor Cyan
    $JanusProjectFile = Join-Path $JanusSourceDir "pyproject.toml"
    if (-not (Test-Path -LiteralPath $JanusProjectFile)) {
        throw "Missing local Janus source: $JanusSourceDir"
    }

    # --no-deps 避免 Janus 仓库把课堂环境中的 CUDA 版 PyTorch 降级为旧版本。
    & $Python -s -m pip install --no-deps $JanusSourceDir
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    & $Python -s -m pip install "transformers>=4.38.2,<4.53" timm accelerate sentencepiece attrdict einops pillow numpy huggingface_hub "piper-tts[zh]"
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    # 立即验证 Janus 的加载代码，防止安装失败被后续命令掩盖。
    & $Python -s -c "from janus.models import MultiModalityCausalLM, VLChatProcessor; print('Janus import OK')"
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    Write-Host "[2/4] Download Janus-Pro-1B" -ForegroundColor Cyan
    & $Python -s -c "from huggingface_hub import snapshot_download; snapshot_download('deepseek-ai/Janus-Pro-1B', local_dir=r'$ImageModelDir')"
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    Write-Host "[3/4] Download Piper Chinese voice" -ForegroundColor Cyan
    & $Python -s -m piper.download_voices zh_CN-huayan-medium --download-dir $VoiceModelDir
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    # 预先下载中文转拼音资源，避免课堂首次点击“生成语音”时再次联网。
    & $Python -s -c "from piper.phonemize_chinese import download_model; download_model(r'$VoiceModelDir\g2pW')"
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    Write-Host "[4/4] Extension models are ready" -ForegroundColor Green
    Write-Host "Restart the main launcher, then open http://127.0.0.1:7860"
} finally { Pop-Location }
