# Deodhai BDAI - Official 2027 Devanagari Production Release v1.0.0 (14 Styles)
# Bodo Digital Archive Initiative (BDAI Organization) - https://github.com/bdai-org/Deodhai
# Compatible with Windows PowerShell 5.1 and PowerShell 7+ (Per-User, No Admin Required)

$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

$CandidateDirs = @(
    (Join-Path $ScriptDir "..\fonts\ttf"),
    (Join-Path $ScriptDir "ttf")
)
$SourceDir = $null
foreach ($d in $CandidateDirs) {
    if (Test-Path $d) { $SourceDir = (Resolve-Path $d).Path; break }
}
if (-not $SourceDir) {
    Write-Host "ERROR: Could not locate 'fonts\ttf' directory." -ForegroundColor Red
    exit 1
}

$UserFontsDir = Join-Path $env:LOCALAPPDATA "Microsoft\Windows\Fonts"
$RegPath = "HKCU:\Software\Microsoft\Windows NT\CurrentVersion\Fonts"

if (-not (Test-Path $UserFontsDir)) { New-Item -ItemType Directory -Path $UserFontsDir -Force | Out-Null }
if (-not (Test-Path $RegPath)) { New-Item -Path $RegPath -Force | Out-Null }

$FontEntries = @(
    @{ File = "DeodhaiBDAI-Thin.ttf";           RegName = "Deodhai BDAI Thin (TrueType)" },
    @{ File = "DeodhaiBDAI-Light.ttf";          RegName = "Deodhai BDAI Light (TrueType)" },
    @{ File = "DeodhaiBDAI-Regular.ttf";        RegName = "Deodhai BDAI Regular (TrueType)" },
    @{ File = "DeodhaiBDAI-Italic.ttf";         RegName = "Deodhai BDAI Italic (TrueType)" },
    @{ File = "DeodhaiBDAI-Medium.ttf";         RegName = "Deodhai BDAI Medium (TrueType)" },
    @{ File = "DeodhaiBDAI-SemiBold.ttf";       RegName = "Deodhai BDAI SemiBold (TrueType)" },
    @{ File = "DeodhaiBDAI-Bold.ttf";           RegName = "Deodhai BDAI Bold (TrueType)" },
    @{ File = "DeodhaiBDAI-BoldItalic.ttf";     RegName = "Deodhai BDAI Bold Italic (TrueType)" },
    @{ File = "DeodhaiBDAI-ExtraBold.ttf";      RegName = "Deodhai BDAI ExtraBold (TrueType)" },
    @{ File = "DeodhaiBDAI-Black.ttf";          RegName = "Deodhai BDAI Black (TrueType)" },
    @{ File = "DeodhaiBDAI-Condensed.ttf";      RegName = "Deodhai BDAI Condensed (TrueType)" },
    @{ File = "DeodhaiBDAI-Expanded.ttf";       RegName = "Deodhai BDAI Expanded (TrueType)" },
    @{ File = "DeodhaiBDAI-Mono.ttf";           RegName = "Deodhai BDAI Mono (TrueType)" },
    @{ File = "DeodhaiBDAI-DisplayOutline.ttf"; RegName = "Deodhai BDAI Display Outline (TrueType)" }
)

Write-Host ("Installing Deodhai BDAI v1.0.0 (14 Styles) from: " + $SourceDir) -ForegroundColor Cyan
$Count = 0
foreach ($E in $FontEntries) {
    $Src = Join-Path $SourceDir $E.File
    $Dst = Join-Path $UserFontsDir $E.File
    if (Test-Path $Src) {
        Copy-Item -Path $Src -Destination $Dst -Force
        New-ItemProperty -Path $RegPath -Name $E.RegName -Value $Dst -PropertyType String -Force | Out-Null
        Write-Host ("  [OK] " + $E.RegName) -ForegroundColor Green
        $Count++
    }
}

$Sig = @'
[DllImport("gdi32.dll", CharSet = CharSet.Unicode)]
public static extern int AddFontResourceW(string lpFileName);
[DllImport("user32.dll", CharSet = CharSet.Auto)]
public static extern IntPtr SendMessageTimeout(IntPtr hWnd, uint Msg, UIntPtr wParam, IntPtr lParam, uint fuFlags, uint uTimeout, out UIntPtr lpdwResult);
'@
try {
    $Win32 = Add-Type -MemberDefinition $Sig -Name "FontNotifyDevaRepo100" -Namespace "Win32" -PassThru
    foreach ($E in $FontEntries) {
        $Dst = Join-Path $UserFontsDir $E.File
        if (Test-Path $Dst) { [void]$Win32::AddFontResourceW($Dst) }
    }
    $Out = [UIntPtr]::Zero
    [void]$Win32::SendMessageTimeout([IntPtr]0xFFFF, 0x001D, [UIntPtr]::Zero, [IntPtr]::Zero, 2, 1000, [ref]$Out)
} catch {}
Write-Host ("Done! Installed " + $Count + " of 14 Deodhai BDAI v1.0.0 fonts.") -ForegroundColor Cyan
