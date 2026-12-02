param(
    [string]$CudaPython = '',
    [string]$Python = 'py'
)
$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
$envDirectory = Join-Path $projectRoot '.venv-sft'
$envPython = Join-Path $envDirectory 'Scripts\python.exe'

function Assert-LastCommand([string]$Step) {
    if ($LASTEXITCODE -ne 0) { throw "$Step failed (exit $LASTEXITCODE)" }
}

if (-not (Test-Path -LiteralPath $envPython)) {
    if ($CudaPython) {
        # Reuse only the source interpreter's parent CUDA packages, without modifying them.
        & $CudaPython -X utf8 -c "import sys,struct,torch; assert sys.version_info[:2] == (3,11) and struct.calcsize('P') == 8; assert torch.__version__.split('+')[0] == '2.5.0' and torch.version.cuda == '11.8', 'torch 2.5.0+cu118 required'"
        Assert-LastCommand 'Source Python check'
        & $CudaPython -m venv --system-site-packages $envDirectory
        Assert-LastCommand 'Create SFT environment'
    } else {
        if ($Python -eq 'py') {
            & $Python -3.11 -m venv $envDirectory
        } else {
            & $Python -m venv $envDirectory
        }
        Assert-LastCommand 'Create SFT environment'
    }
}
& $envPython -X utf8 -c "import sys,struct; assert sys.version_info[:2] == (3,11) and struct.calcsize('P') == 8"
Assert-LastCommand 'SFT Python check'
& $envPython -X utf8 -c "import torch; assert torch.__version__.split('+')[0] == '2.5.0' and torch.version.cuda == '11.8'"
if ($LASTEXITCODE -ne 0) {
    & $envPython -X utf8 -m pip install torch==2.5.0 --index-url https://download.pytorch.org/whl/cu118
    Assert-LastCommand 'Install CUDA torch'
}
& $envPython -X utf8 -m pip install -r (Join-Path $projectRoot 'requirements-sft.txt') -c (Join-Path $projectRoot 'requirements-sft.lock.txt')
Assert-LastCommand 'Install SFT dependencies'
& $envPython -X utf8 -m pip check
Assert-LastCommand 'Dependency consistency check'
Write-Host "SFT environment ready: $envPython"
Write-Host 'No teacher collection, model loading, training or inference was started.'
