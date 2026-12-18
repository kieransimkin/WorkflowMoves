$ErrorActionPreference = 'Stop'
$rasterCli = Join-Path $PSScriptRoot 'rastermoves/0.8.0/CUDA/RasterMovesCLI.exe'
$rasterModels = Join-Path $PSScriptRoot 'rastermoves/models'
if (-not (Test-Path -LiteralPath $rasterCli)) { throw 'RasterMoves runtime is missing.' }
$rasterSettings = @{ RASTERMOVES_CACHE = $rasterModels; HF_HOME = (Join-Path $rasterModels 'huggingface'); TORCH_HOME = (Join-Path $rasterModels 'torch') }
$rasterPrevious = @{}
foreach ($rasterName in $rasterSettings.Keys) { $rasterPrevious[$rasterName] = [Environment]::GetEnvironmentVariable($rasterName,'Process') }
try {
    foreach ($rasterName in $rasterSettings.Keys) { [Environment]::SetEnvironmentVariable($rasterName,$rasterSettings[$rasterName],'Process') }
    & $rasterCli @args
    $rasterExit = $LASTEXITCODE
} finally {
    foreach ($rasterName in $rasterSettings.Keys) { [Environment]::SetEnvironmentVariable($rasterName,$rasterPrevious[$rasterName],'Process') }
}
exit $rasterExit
