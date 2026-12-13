[CmdletBinding(PositionalBinding = $false)]
param([switch]$Releases, [Parameter(ValueFromRemainingArguments = $true)][string[]]$ToolArguments)
$ErrorActionPreference = 'Stop'
$danceflowPython = Join-Path $PSScriptRoot 'DanceFlow/.venv-0.1.22/Scripts/python.exe'
if (-not (Test-Path -LiteralPath $danceflowPython)) { throw 'The released DanceFlow toolkit runtime is missing; use the official release preflight route.' }
$config = Join-Path $PSScriptRoot 'DanceFlow/runtime-config.current.json'
if (-not $env:DANCEFLOW_RUNTIME_CONFIG -and (Test-Path -LiteralPath $config -PathType Leaf)) { $env:DANCEFLOW_RUNTIME_CONFIG = $config }
if ($Releases) { & $danceflowPython -X utf8 -m danceflow_agents.releases @ToolArguments }
else { & $danceflowPython -X utf8 -m danceflow_agents.server @ToolArguments }
exit $LASTEXITCODE
