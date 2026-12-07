$ErrorActionPreference = 'Stop'
$expected = 'ad6459c3ecde5f5b191c64d9d9097bcde7f1d48e4ccddc3ce346692b7bade4f3'
$names = 0..3 | ForEach-Object { 'Almanca_K98.pdf.part-{0:D2}' -f $_ }
foreach ($name in $names) {
    if (!(Test-Path -LiteralPath (Join-Path $PSScriptRoot $name) -PathType Leaf)) { throw "Eksik dosya $name" }
}
$destination = Join-Path $PSScriptRoot 'Almanca_K98.pdf'
$temporary = "$destination.tmp"
$output = [IO.File]::Open($temporary, [IO.FileMode]::CreateNew)
try {
    foreach ($name in $names) {
        $part = [IO.File]::OpenRead((Join-Path $PSScriptRoot $name))
        try { $part.CopyTo($output) } finally { $part.Dispose() }
    }
} finally { $output.Dispose() }
if ((Get-FileHash -LiteralPath $temporary -Algorithm SHA256).Hash -ne $expected) {
    Remove-Item -LiteralPath $temporary
    throw 'PDF SHA-256 eslesmesi basarisiz.'
}
Move-Item -LiteralPath $temporary -Destination $destination
Write-Output $destination
