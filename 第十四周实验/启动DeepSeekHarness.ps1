# 教学说明：本文件用于实现本周实验中与该文件对应的可运行功能。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

$ErrorActionPreference = "Stop"

$node = Get-Command node -ErrorAction SilentlyContinue
if (-not $node) {
    throw "Node.js was not found. Install Node.js 22.19+ (22.x) or 24.2+ first."
}
$versionText = (& node --version).Trim()
if ($versionText -notmatch '^v(\d+)\.(\d+)\.(\d+)') {
    throw "Cannot parse Node.js version: $versionText"
}
$major = [int]$Matches[1]
$minor = [int]$Matches[2]
$supported = (($major -eq 22) -and ($minor -ge 19)) -or (($major -eq 24) -and ($minor -ge 2)) -or ($major -gt 24)
if (-not $supported) {
    throw "Current Node.js is $versionText. Install Node.js 22.19+ (22.x) or 24.2+, reopen PowerShell, and run this script again."
}

$baseUrl = if ($env:WEEK14_MODEL_BASE_URL) { $env:WEEK14_MODEL_BASE_URL.TrimEnd('/') } else { "http://127.0.0.1:8000/v1" }
$modelName = if ($env:WEEK14_MODEL_NAME) { $env:WEEK14_MODEL_NAME } else { "learning-companion" }

try {
    $models = Invoke-RestMethod -Uri "$baseUrl/models" -TimeoutSec 15
} catch {
    throw "The raw model API is unavailable at $baseUrl. Start the model service first. $($_.Exception.Message)"
}
$ids = @($models.data | ForEach-Object { $_.id })
if ($ids -notcontains $modelName) {
    throw "Model '$modelName' was not returned by $baseUrl/models. Available: $($ids -join ', ')"
}

# LoRA模型项可能不单独显示上下文，此时沿parent读取共享的基础模型限制。
$modelInfo = $models.data | Where-Object { $_.id -eq $modelName } | Select-Object -First 1
$contextWindow = $modelInfo.max_model_len
if (-not $contextWindow -and $modelInfo.parent) {
    $baseModelInfo = $models.data | Where-Object { $_.id -eq $modelInfo.parent } | Select-Object -First 1
    $contextWindow = $baseModelInfo.max_model_len
}
if ($contextWindow -and ([int]$contextWindow -lt 8192)) {
    throw "The running model service only supports $contextWindow tokens. Stop the old Week 10 service, then run classroom/step05_start_harness_model.sh in WSL."
}

Write-Host "Raw model API ready: $baseUrl ($modelName)"
$contextLabel = if ($contextWindow) { $contextWindow } else { "unknown" }
Write-Host "Model context: $contextLabel"
Write-Host "The page on port 3080 is the official DeepSeek Harness Web UI downloaded by npx, not a course-made page."
Write-Host "In Harness, add a custom provider with this base URL and model ID."
Write-Host "Do not enter the LangGraph Agent API or port 3080 as the model base URL."

# 把npm缓存放在当前Conda环境或用户目录，避免写入C:\Program Files导致EPERM。
if (-not $env:NPM_CONFIG_CACHE) {
    $cacheRoot = if ($env:CONDA_PREFIX) { $env:CONDA_PREFIX } else { $env:LOCALAPPDATA }
    $env:NPM_CONFIG_CACHE = Join-Path $cacheRoot "npm-cache"
}
New-Item -ItemType Directory -Force -Path $env:NPM_CONFIG_CACHE | Out-Null

# 已下载过的依赖优先复用本地缓存；首次运行仍会从npm仓库下载固定版本。
$env:NPM_CONFIG_PREFER_OFFLINE = "true"
Write-Host "For a new conversation, choose the Minimal agent preset instead of Standard."
Write-Host "Minimal mode reduces the base request; the 8192-token single-user service leaves room for its tool schemas."

# 首次运行仍由npx下载固定版本；已有缓存时直接启动dsh，跳过缓慢的包解析过程。
$cachedDsh = Get-ChildItem -Path (Join-Path $env:NPM_CONFIG_CACHE "_npx\*\node_modules\.bin\dsh.cmd") -File -ErrorAction SilentlyContinue |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 1
if ($cachedDsh) {
    Write-Host "Using cached Harness: $($cachedDsh.FullName)"
    & $cachedDsh.FullName web
    exit $LASTEXITCODE
}
npx --yes "@deepseek-ai/dsh@0.1.1-rc.2" web
