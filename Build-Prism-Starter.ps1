param([ValidateSet('Windows', 'Linux')][string]$Target = 'Windows')

$ErrorActionPreference = 'Stop'

$distRoot = Join-Path $PSScriptRoot 'dist'
$stagingRoot = Join-Path $distRoot '.prism-staging'
$minecraftRoot = Join-Path $stagingRoot 'minecraft'
$packDefinition = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'pack.toml')
if ($packDefinition -notmatch '(?m)^version\s*=\s*"([^"]+)"\s*$') {
    throw 'Could not read the version from pack.toml.'
}
$packVersion = $Matches[1]
$outputPath = Join-Path $distRoot "C&E 1.21.1 Prism Starter-$packVersion.zip"
if ($Target -eq 'Linux') {
    $stagingRoot = Join-Path $distRoot '.prism-linux-staging'
    $minecraftRoot = Join-Path $stagingRoot 'minecraft'
    $outputPath = Join-Path $distRoot "CE-Prism-Linux-$packVersion.zip"
}
$bootstrapUrl = 'https://github.com/packwiz/packwiz-installer-bootstrap/releases/download/v0.0.3/packwiz-installer-bootstrap.jar'

if (Test-Path -LiteralPath $stagingRoot) {
    Remove-Item -LiteralPath $stagingRoot -Recurse -Force
}

New-Item -ItemType Directory -Force -Path $minecraftRoot | Out-Null
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'prism\instance.cfg') -Destination $stagingRoot
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'prism\mmc-pack.json') -Destination $stagingRoot
if ($Target -eq 'Linux') {
    $cfg = Join-Path $stagingRoot 'instance.cfg'
    $hook = 'PreLaunchCommand=\"$INST_JAVA\" -jar packwiz-installer-bootstrap.jar https://evander-davis.github.io/ce-minecraft-pack/pack.toml'
    $lines = Get-Content -LiteralPath $cfg | ForEach-Object {
        if ($_ -like 'PreLaunchCommand=*') { $hook }
        elseif ($_ -like 'name=*') { 'name=C&E 1.21.1 Linux' }
        else { $_ }
    }
    if ($hook -cnotin $lines -or 'OverrideCommands=true' -cnotin $lines) {
        throw 'Missing Linux Packwiz command or disabled pre-launch commands.'
    }
    Set-Content -LiteralPath $cfg -Value $lines -Encoding ASCII
} else {
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'ce-prelaunch.ps1') -Destination $minecraftRoot
}
Invoke-WebRequest -Uri $bootstrapUrl -OutFile (Join-Path $minecraftRoot 'packwiz-installer-bootstrap.jar')

if ((Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $minecraftRoot 'packwiz-installer-bootstrap.jar')).Hash -ne 'a8fbb24dc604278e97f4688e82d3d91a318b98efc08d5dbfcbcbcab6443d116c') {
    throw 'Packwiz bootstrap verification failed.'
}

if (Test-Path -LiteralPath $outputPath) {
    Remove-Item -LiteralPath $outputPath -Force
}

Compress-Archive -Path (Join-Path $stagingRoot '*') -DestinationPath $outputPath -CompressionLevel Optimal
Remove-Item -LiteralPath $stagingRoot -Recurse -Force

$hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $outputPath).Hash
Write-Output "Created: $outputPath"
Write-Output "SHA256: $hash"
