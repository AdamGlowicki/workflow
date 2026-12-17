[CmdletBinding()]
param(
    [string]$Destination = (Join-Path $HOME ".copilot\instructions"),
    [switch]$Force
)

$ErrorActionPreference = "Stop"

$workflowRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$workflowInstructions = Join-Path $workflowRoot "AGENTS.md"
$starterTemplate = Join-Path $workflowRoot "templates\global-copilot-instructions.md"

if (-not (Test-Path -LiteralPath $workflowInstructions -PathType Leaf)) {
    throw "Workflow instructions not found: $workflowInstructions"
}

if (-not (Test-Path -LiteralPath $starterTemplate -PathType Leaf)) {
    throw "Starter template not found: $starterTemplate"
}

$targetDirectory = [System.IO.Path]::GetFullPath($Destination)
$targetFile = Join-Path $targetDirectory "agent-workflow.instructions.md"

New-Item -ItemType Directory -Path $targetDirectory -Force | Out-Null

if ((Test-Path -LiteralPath $targetFile -PathType Leaf) -and -not $Force) {
    throw "File already exists: $targetFile. Review it first, or rerun with -Force to back it up and replace it."
}

if (Test-Path -LiteralPath $targetFile -PathType Leaf) {
    $timestamp = Get-Date -Format "yyyyMMdd-HHmmssfff"
    $backupFile = "$targetFile.$timestamp.bak"
    Copy-Item -LiteralPath $targetFile -Destination $backupFile
    Write-Output "Existing instructions backed up to: $backupFile"
}

$content = Get-Content -LiteralPath $starterTemplate -Raw
$content = $content.Replace("{{WORKFLOW_AGENTS_PATH}}", $workflowInstructions)
Set-Content -LiteralPath $targetFile -Value $content -Encoding UTF8

Write-Output "Installed global Copilot starter: $targetFile"
Write-Output "Workflow source: $workflowInstructions"
Write-Output "Confirm WebStorm's Copilot Instructions setting includes this directory."
