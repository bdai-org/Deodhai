param([switch]$AddToStartup)
$ErrorActionPreference = "Stop"
$Dir = Split-Path -Parent $MyInvocation.MyCommand.Path
$TargetPyw = Join-Path $Dir "Typing_IME.pyw"
$PywCmd = Get-Command pythonw.exe -ErrorAction SilentlyContinue
if (-not $PywCmd) { $PywCmd = Get-Command pyw.exe -ErrorAction SilentlyContinue }
if (-not $PywCmd) { Write-Host "ERROR: pythonw.exe not found." -ForegroundColor Red; exit 1 }
$Wsh = New-Object -ComObject WScript.Shell
function Make-Link {
    param([string]$LnkPath)
    $Sc = $Wsh.CreateShortcut($LnkPath)
    $Sc.TargetPath = $PywCmd.Source
    $Sc.Arguments = '"' + $TargetPyw + '"'
    $Sc.WorkingDirectory = $Dir
    $Sc.Description = "Deodhai BDAI INSCRIPT + Phonetic IME (v1.1)"
    $Sc.Save()
    Write-Host ("  [OK] " + $LnkPath) -ForegroundColor Green
}
Make-Link -LnkPath (Join-Path ([Environment]::GetFolderPath("Desktop")) "Deodhai BDAI INSCRIPT IME.lnk")
if ($AddToStartup) {
    Make-Link -LnkPath (Join-Path ([Environment]::GetFolderPath("Startup")) "Deodhai BDAI INSCRIPT IME.lnk")
}
