param(
    [string]$Version = "1.0.0"
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$dist = Join-Path $root "dist"
$stage = Join-Path $dist "mellow-ochre"
$archive = Join-Path $dist "mellow-ochre-$Version.zip"

if (Test-Path $stage) {
    Remove-Item -LiteralPath $stage -Recurse -Force
}

New-Item -ItemType Directory -Path $stage -Force | Out-Null
Copy-Item -LiteralPath (Join-Path $root "manifest.json") -Destination $stage
Copy-Item -LiteralPath (Join-Path $root "_locales") -Destination $stage -Recurse
Copy-Item -LiteralPath (Join-Path $root "icons") -Destination $stage -Recurse

if (Test-Path $archive) {
    Remove-Item -LiteralPath $archive -Force
}

Compress-Archive -Path (Join-Path $stage "*") -DestinationPath $archive
Write-Host "Created $archive"
