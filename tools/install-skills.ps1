param(
    [string] $UserHome = [Environment]::GetFolderPath('UserProfile')
)

$ErrorActionPreference = 'Stop'
$sourceRoot = Join-Path (Split-Path -Parent $PSScriptRoot) 'skills'
$skillNames = 'ideate', 'save-doc', 'recall'
$claude = Join-Path $UserHome '.claude/skills'
$codex = Join-Path $UserHome '.agents/skills'
$antigravity = Join-Path $UserHome '.gemini/config/skills'

foreach ($root in $claude, $codex, $antigravity) {
    New-Item -ItemType Directory -Force -Path $root | Out-Null
}

foreach ($root in $claude, $codex) {
    foreach ($name in $skillNames) {
        $source = Join-Path $sourceRoot $name
        $destination = Join-Path $root $name
        $existing = Get-Item -LiteralPath $destination -Force -ErrorAction SilentlyContinue
        if ($existing) {
            if ($existing.LinkType -ne 'Junction' -or $existing.Target -ne $source) {
                throw "Existing skill at $destination points elsewhere or is a real directory."
            }
        } else {
            New-Item -ItemType Junction -Path $destination -Target $source | Out-Null
        }
        "Linked $destination"
    }
}

$helperSource = Join-Path $sourceRoot 'shared_utils.py'
$helper = Join-Path $antigravity 'shared_utils.py'
$helperMarker = Join-Path $antigravity '.my-agent-skills-shared-utils'
if (Test-Path -LiteralPath $helper) {
    if (!(Test-Path -LiteralPath $helperMarker) -or
        (Get-Content -Raw -LiteralPath $helperMarker).Trim() -ne $helperSource -or
        (Get-Item -LiteralPath $helper -Force).LinkType) {
        throw "Existing helper at $helper is not managed by this checkout."
    }
}
Copy-Item -LiteralPath $helperSource -Destination $helper -Force
Set-Content -LiteralPath $helperMarker -Value $helperSource -Encoding utf8

foreach ($name in $skillNames) {
    $source = Join-Path $sourceRoot $name
    $destination = Join-Path $antigravity $name
    $marker = Join-Path $destination '.mirrored-from'
    $existing = Get-Item -LiteralPath $destination -Force -ErrorAction SilentlyContinue
    if ($existing -and (!$existing.PSIsContainer -or $existing.LinkType -or
        !(Test-Path -LiteralPath $marker) -or (Get-Content -Raw -LiteralPath $marker).Trim() -ne $source)) {
        throw "Existing skill at $destination is not managed by this checkout."
    }
    New-Item -ItemType Directory -Force -Path $destination | Out-Null
    Set-Content -LiteralPath $marker -Value $source -Encoding utf8
    & robocopy $source $destination /E /XD __pycache__ /XF .mirrored-from '*.pyc' /XJ /NFL /NDL /NJH /NJS /NP | Out-Null
    if ($LASTEXITCODE -ge 8) { throw "Copy failed for $name (robocopy exit $LASTEXITCODE)." }
    "Copied $destination"
}
exit 0
