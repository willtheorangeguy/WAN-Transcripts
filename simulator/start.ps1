$ErrorActionPreference = "Stop"
if (Get-NetTCPConnection -LocalPort 7867 -State Listen -ErrorAction SilentlyContinue) {
    Write-Output "The interface port is in use. Check http://127.0.0.1:7867"
    return
}
Push-Location $PSScriptRoot
try {
    python -B app.py
} finally {
    Pop-Location
}
