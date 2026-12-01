# 教学说明：本文件用于实现本周实验中与该文件对应的可运行功能。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

$ErrorActionPreference = "Stop"
$ProjectDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$PythonCommand = Get-Command python -ErrorAction Stop
$Python = $PythonCommand.Source
$OllamaCommand = Get-Command ollama -ErrorAction SilentlyContinue
$Ollama = if ($OllamaCommand) { $OllamaCommand.Source } else { Join-Path $env:LOCALAPPDATA "Programs\Ollama\ollama.exe" }

if (-not $env:CONDA_PREFIX) { throw "Activate llm-course before running this script." }
$EnvironmentName = Split-Path -Leaf $env:CONDA_PREFIX
if ($EnvironmentName -ne "llm-course") { throw "Current Conda environment is '$EnvironmentName'. Run: conda activate llm-course" }
if (-not (Test-Path -LiteralPath $Ollama)) { throw "Ollama not found. Install from https://ollama.com/download/windows" }

Push-Location $ProjectDir
try {
    Write-Host "[1/5] Install or verify Python dependencies" -ForegroundColor Cyan
    & $Python -s -m pip install -r ".\requirements.txt"
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    Write-Host "[2/5] Start local Ollama service" -ForegroundColor Cyan
    try { Invoke-RestMethod "http://127.0.0.1:11434/api/tags" -TimeoutSec 2 | Out-Null }
    catch { Start-Process -FilePath $Ollama -ArgumentList "serve" -WindowStyle Hidden; Start-Sleep -Seconds 3 }

    Write-Host "[3/5] Pull qwen2.5vl:3b-q4_K_M (about 3.2 GB, resumable)" -ForegroundColor Cyan
    & $Ollama pull "qwen2.5vl:3b-q4_K_M"
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    Write-Host "[4/5] Check local environment" -ForegroundColor Cyan
    & $Python -s ".\classroom\check_environment.py"
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    Write-Host "[5/5] Start http://127.0.0.1:7860" -ForegroundColor Green
    & $Python -s ".\classroom\app.py" --port 7860
} finally { Pop-Location }
