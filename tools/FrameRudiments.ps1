$ErrorActionPreference = 'Stop'
$frameRuntime = Join-Path $PSScriptRoot 'FrameRudiments/local/runtimes/1.10.0/Scripts/python.exe'
if (-not (Test-Path -LiteralPath $frameRuntime)) { throw 'FrameRudiments runtime missing; see Tools/FrameRudiments/README.md.' }
$frameFFmpeg = Join-Path $PSScriptRoot 'ffmpeg/ffmpeg-9.0.1-full_build/bin/ffmpeg.exe'
if (-not $env:FRAMERUDIMENTS_FFMPEG -and (Test-Path -LiteralPath $frameFFmpeg)) {
    $env:FRAMERUDIMENTS_FFMPEG = $frameFFmpeg
}
$frameEffectConfig = Join-Path $PSScriptRoot 'FrameRudiments/local/effects-runtime.json'
if (Test-Path -LiteralPath $frameEffectConfig) {
    $frameEffectEnvironment = (Get-Content -Raw -LiteralPath $frameEffectConfig | ConvertFrom-Json).environment
    $frameAllowedVariables = @('FRAMERUDIMENTS_BUTTERCHURN_RUNTIME', 'FRAMERUDIMENTS_BROWSER', 'FRAMERUDIMENTS_NODE', 'FRAMERUDIMENTS_PROJECTM_LIBRARY', 'FRAMERUDIMENTS_PROJECTM_DLL_DIRS')
    foreach ($frameVariable in $frameEffectEnvironment.PSObject.Properties) {
        if ($frameVariable.Name -notin $frameAllowedVariables -or $frameVariable.Value -isnot [string]) { throw 'Invalid FrameRudiments effects runtime configuration.' }
        if (-not [Environment]::GetEnvironmentVariable($frameVariable.Name, 'Process')) {
            [Environment]::SetEnvironmentVariable($frameVariable.Name, $frameVariable.Value, 'Process')
        }
    }
}
$frameRasterPackage = Join-Path $PSScriptRoot 'rastermoves/0.8.0/python'
if (-not (Test-Path -LiteralPath (Join-Path $frameRasterPackage 'rastermoves-0.8.0.dist-info/METADATA') -PathType Leaf)) {
    throw 'The RasterMoves 0.8.0 Python wheel is missing. See Workflows/danceflow-runtime-versions.md.'
}
$framePreviousPath = $env:PYTHONPATH
try {
    $env:PYTHONPATH = (@($frameRasterPackage, $framePreviousPath) | Where-Object { $_ }) -join [IO.Path]::PathSeparator
    & $frameRuntime -P -X utf8 -m framerudiments @args
    $frameStatus = $LASTEXITCODE
} finally {
    $env:PYTHONPATH = $framePreviousPath
}
exit $frameStatus
