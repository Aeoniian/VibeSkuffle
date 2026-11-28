# Builds Mugetsu (Windows; version in $version below) (performance-tuned Ruffle) plus the Skua bridge (patches\skua.patch).
param([switch]$NoPgo)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User') + ";$env:USERPROFILE\.cargo\bin"
# Keep patch files and sources byte-exact (Git for Windows would otherwise switch them to CRLF).
$env:GIT_CONFIG_PARAMETERS = "'core.autocrlf=false'"
$env:RUSTUP_TOOLCHAIN = '1.99.0'

$version = '2.0.3'
$expectedCommit = '986bb349a1c403b3fa6c09f0613f329b1478c5af'
$mugetsu = Join-Path $root 'mugetsu'
if (-not (Test-Path (Join-Path $mugetsu '.git'))) {
    Write-Host "== Downloading Mugetsu $version source"
    git -c advice.detachedHead=false clone -q --depth 1 --branch "v$version" https://github.com/mugetsu-aqw/mugetsu.git $mugetsu
    if ($LASTEXITCODE -ne 0) { throw "git clone failed" }
} else {
    $have = try { git -C $mugetsu describe --tags --exact-match 2>$null } catch { "" }
    if ($have -ne "v$version") {
        throw "This source folder is at $have. Build v$version in a fresh source folder to preserve the existing checkout."
    }
}
if ((git -C $mugetsu rev-parse HEAD) -ne $expectedCommit) { throw "Unexpected Mugetsu source commit" }
Write-Host "== Mugetsu v$version ($(git -C $mugetsu rev-parse --short HEAD))"
$source = Join-Path $mugetsu 'source'
Copy-Item -Force (Join-Path $root 'patches\skua.patch') (Join-Path $source 'patches\skua.patch')

# Mugetsu's build script, with one more step: apply skua.patch after Mugetsu's own patch.
$script = Get-Content -Raw (Join-Path $source 'build-windows.ps1')
$anchor = 'if ($PrepareOnly) {'
if (-not $script.Contains($anchor)) { throw "build-windows.ps1 changed; can't find where to add skua.patch" }
$script = $script.Replace($anchor, "Run git @('-C', `$ruffle, 'apply', '--whitespace=nowarn', (Join-Path `$root 'patches\skua.patch'))`r`n`r`n" + $anchor)
$patched = Join-Path $source 'build-skua.ps1'
Set-Content -Path $patched -Value $script -Encoding UTF8

Write-Host "== Building (this takes a while)"
$started = Get-Date
if ($NoPgo) { & $patched -NoPgo } else { & $patched }
Write-Host ("== Build took {0:N0} min" -f ((Get-Date) - $started).TotalMinutes)

$exe = Join-Path $source 'build\out\Mugetsu.exe'
if (-not (Test-Path $exe)) { throw "Mugetsu.exe wasn't built" }
$out = Join-Path $root 'out\ruffle'
New-Item -ItemType Directory -Force $out | Out-Null
Copy-Item -Force $exe $out
Copy-Item -Force -Recurse (Join-Path $source 'release\*') $out
Write-Host "== Built $out\Mugetsu.exe"
