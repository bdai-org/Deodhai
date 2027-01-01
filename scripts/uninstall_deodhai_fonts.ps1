# Deodhai BDAI 14-Style Font Suite - Clean Uninstaller for Windows 10 / 11
# Bodo Digital Archive Initiative (BDAI Organization) - Anjay Daimary
# Compatible with Windows PowerShell 5.1 and PowerShell 7+
#
# Usage:
#   Standard (removes all Deodhai BDAI v1/v2/v3 per-user fonts, plus system-wide if run as Admin):
#     powershell -ExecutionPolicy Bypass -File .\uninstall_deodhai_fonts.ps1
#
#   Also clear Windows Font Cache (requires Run as Administrator):
#     powershell -ExecutionPolicy Bypass -File .\uninstall_deodhai_fonts.ps1 -ClearFontCache
#
#   Also remove older Neo-Deodhai / BoroDeodhai test builds:
#     powershell -ExecutionPolicy Bypass -File .\uninstall_deodhai_fonts.ps1 -IncludeAllDeodhai

param(
    [switch]$ClearFontCache,
    [switch]$IncludeAllDeodhai
)

$ErrorActionPreference = "Continue"

function Test-IsAdmin {
    $id = [Security.Principal.WindowsIdentity]::GetCurrent()
    $pr = New-Object Security.Principal.WindowsPrincipal($id)
    return $pr.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

$IsAdmin = Test-IsAdmin

$Win32Sig = @'
[DllImport("gdi32.dll", CharSet = CharSet.Unicode)]
public static extern bool RemoveFontResourceW(string lpFileName);
[DllImport("user32.dll", CharSet = CharSet.Auto)]
public static extern IntPtr SendMessageTimeout(IntPtr hWnd, uint Msg, UIntPtr wParam, UIntPtr lParam, uint fuFlags, uint uTimeout, out UIntPtr lpdwResult);
[DllImport("kernel32.dll", CharSet = CharSet.Unicode, SetLastError = true)]
public static extern bool MoveFileExW(string lpExistingFileName, string lpNewFileName, uint dwFlags);
'@

try {
    $Win32 = Add-Type -MemberDefinition $Win32Sig -Name "FontCleanupBDAI" -Namespace "Win32" -PassThru
} catch {
    $Win32 = $null
}

$NamePatterns = @("Deodhai BDAI*", "DeodhaiBDAI*")
$FilePatterns = @("DeodhaiBDAI*.ttf", "DeodhaiBDAI*.otf")

if ($IncludeAllDeodhai) {
    $NamePatterns += @("*Deodhai*")
    $FilePatterns += @("*Deodhai*.ttf", "*Deodhai*.otf")
}

function Match-AnyPattern {
    param([string]$Text, [string[]]$Patterns)
    foreach ($p in $Patterns) {
        if ($Text -like $p) { return $true }
    }
    return $false
}

function Remove-FontScope {
    param(
        [string]$ScopeLabel,
        [string]$RegPath,
        [string]$FontDir,
        [bool]$CanModify
    )

    Write-Host ""
    Write-Host ("--- Checking " + $ScopeLabel + " ---") -ForegroundColor Cyan

    $RemovedReg = 0
    $RemovedFiles = 0
    $LockedFiles = @()
    $FilesToDelete = New-Object System.Collections.Generic.HashSet[string]([StringComparer]::OrdinalIgnoreCase)

    if (Test-Path $RegPath) {
        $RegItem = Get-Item -Path $RegPath -ErrorAction SilentlyContinue
        if ($null -ne $RegItem) {
            foreach ($PropName in $RegItem.GetValueNames()) {
                $PropVal = [string]$RegItem.GetValue($PropName)
                $MatchName = Match-AnyPattern -Text $PropName -Patterns $NamePatterns
                $MatchVal  = Match-AnyPattern -Text (Split-Path -Leaf $PropVal) -Patterns $FilePatterns

                if ($MatchName -or $MatchVal) {
                    if (-not $CanModify) {
                        Write-Host ("  [NEEDS ADMIN] Found system entry: " + $PropName) -ForegroundColor Yellow
                        continue
                    }

                    $FullPath = if ([System.IO.Path]::IsPathRooted($PropVal)) {
                        $PropVal
                    } else {
                        Join-Path $FontDir $PropVal
                    }
                    [void]$FilesToDelete.Add($FullPath)

                    if ($null -ne $Win32 -and (Test-Path $FullPath)) {
                        [void]$Win32::RemoveFontResourceW($FullPath)
                    }

                    try {
                        Remove-ItemProperty -Path $RegPath -Name $PropName -Force -ErrorAction Stop
                        Write-Host ("  [UNLINKED REG] " + $PropName) -ForegroundColor Green
                        $RemovedReg++
                    } catch {
                        Write-Host ("  [REG ERROR] " + $PropName + " -> " + $_.Exception.Message) -ForegroundColor Red
                    }
                }
            }
        }
    }

    if (Test-Path $FontDir) {
        foreach ($fp in $FilePatterns) {
            Get-ChildItem -Path $FontDir -Filter $fp -File -ErrorAction SilentlyContinue | ForEach-Object {
                [void]$FilesToDelete.Add($_.FullName)
            }
        }
    }

    foreach ($FilePath in $FilesToDelete) {
        if (-not (Test-Path $FilePath)) { continue }
        if (-not $CanModify) {
            Write-Host ("  [NEEDS ADMIN] Found system file: " + $FilePath) -ForegroundColor Yellow
            continue
        }
        if ($null -ne $Win32) {
            [void]$Win32::RemoveFontResourceW($FilePath)
        }
        try {
            Remove-Item -Path $FilePath -Force -ErrorAction Stop
            Write-Host ("  [DELETED FILE] " + (Split-Path -Leaf $FilePath)) -ForegroundColor Green
            $RemovedFiles++
        } catch {
            if ($IsAdmin -and $null -ne $Win32) {
                # Schedule deletion on next Windows reboot (MOVEFILE_DELAY_UNTIL_REBOOT = 4)
                $ok = $Win32::MoveFileExW($FilePath, $null, 4)
                if ($ok) {
                    Write-Host ("  [QUEUED ON REBOOT] File in use: " + (Split-Path -Leaf $FilePath)) -ForegroundColor Yellow
                } else {
                    Write-Host ("  [LOCKED] Close Word/Notepad/VS Code and retry: " + (Split-Path -Leaf $FilePath)) -ForegroundColor Red
                }
            } else {
                Write-Host ("  [LOCKED] Close Word/Notepad/VS Code and retry: " + (Split-Path -Leaf $FilePath)) -ForegroundColor Red
            }
            $LockedFiles += $FilePath
        }
    }

    if ($RemovedReg -eq 0 -and $RemovedFiles -eq 0 -and $LockedFiles.Count -eq 0) {
        Write-Host ("  No matching fonts found in " + $ScopeLabel + ".") -ForegroundColor DarkGray
    }

    return @{ Reg = $RemovedReg; Files = $RemovedFiles; Locked = $LockedFiles.Count }
}

Write-Host "=================================================================" -ForegroundColor Cyan
Write-Host " Deodhai BDAI Font Suite - Clean Uninstaller (Windows 10/11)" -ForegroundColor Cyan
Write-Host "=================================================================" -ForegroundColor Cyan
Write-Host "TIP: Close MS Word, Notepad, and VS Code before uninstalling so" -ForegroundColor Gray
Write-Host "     no font files are locked in memory." -ForegroundColor Gray

# 1. Per-User Scope (No Admin required)
$UserDir = Join-Path $env:LOCALAPPDATA "Microsoft\Windows\Fonts"
$UserReg = "HKCU:\Software\Microsoft\Windows NT\CurrentVersion\Fonts"
$ResUser = Remove-FontScope -ScopeLabel "Per-User Fonts (HKCU)" -RegPath $UserReg -FontDir $UserDir -CanModify $true

# 2. System-Wide Scope (Admin required to modify, always scanned to warn user)
$SysDir = Join-Path $env:WINDIR "Fonts"
$SysReg = "HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts"
$ResSys = Remove-FontScope -ScopeLabel "All-Users System Fonts (HKLM)" -RegPath $SysReg -FontDir $SysDir -CanModify $IsAdmin

# Broadcast WM_FONTCHANGE to all running Windows apps
if ($null -ne $Win32) {
    $Out = [UIntPtr]::Zero
    [void]$Win32::SendMessageTimeout([IntPtr]0xFFFF, 0x001D, [UIntPtr]::Zero, [UIntPtr]::Zero, 2, 1000, [ref]$Out)
}

# 3. Optional Windows Font Cache Reset (requires Administrator)
if ($ClearFontCache) {
    Write-Host ""
    Write-Host "--- Rebuilding Windows Font Cache ---" -ForegroundColor Cyan
    if (-not $IsAdmin) {
        Write-Host "  [SKIPPED] Clearing Windows Font Cache requires Run as Administrator." -ForegroundColor Yellow
    } else {
        try {
            Stop-Service -Name "FontCache" -Force -ErrorAction SilentlyContinue
            Start-Sleep -Milliseconds 600
            $CacheDir = Join-Path $env:WINDIR "ServiceProfiles\LocalService\AppData\Local\FontCache"
            if (Test-Path $CacheDir) {
                Get-ChildItem -Path $CacheDir -Filter "*FontCache*" -Force -ErrorAction SilentlyContinue |
                    Remove-Item -Force -ErrorAction SilentlyContinue
            }
            $LegacyCache = Join-Path $env:WINDIR "System32\FNTCACHE.DAT"
            if (Test-Path $LegacyCache) {
                Remove-Item -Path $LegacyCache -Force -ErrorAction SilentlyContinue
            }
            Start-Service -Name "FontCache" -ErrorAction SilentlyContinue
            Write-Host "  [OK] Windows Font Cache cleared and service restarted." -ForegroundColor Green
        } catch {
            Write-Host ("  [WARN] Font Cache reset warning: " + $_.Exception.Message) -ForegroundColor Yellow
        }
    }
}

Write-Host ""
Write-Host "=================================================================" -ForegroundColor Cyan
Write-Host ("Summary: Unlinked " + ($ResUser.Reg + $ResSys.Reg) + " registry entries, deleted " + ($ResUser.Files + $ResSys.Files) + " font files.") -ForegroundColor Green
if (($ResUser.Locked + $ResSys.Locked) -gt 0) {
    Write-Host "Some files were locked in use. Restart Windows, then install v3.000." -ForegroundColor Yellow
} else {
    Write-Host "Clean removal complete. You can now run install_windows_fonts.ps1 from v3.000." -ForegroundColor Cyan
}
Write-Host "=================================================================" -ForegroundColor Cyan
