# TL SDK 三级自检（Windows PowerShell）
#   L1 语法   L2 编译链接/导入   L3 无硬件运行（到"连接失败"即通过）
#
# 用法：
#   powershell -ExecutionPolicy Bypass -File check_build_windows.ps1 -Root <devkit>
#   powershell -ExecutionPolicy Bypass -File check_build_windows.ps1 -Root <devkit> -Ip 192.168.1.13
#
# 退出码：0 全通过；1 有失败；2 环境不满足
#
# 状态（2026-12-05）：**尚未在 Windows 实机验证**。
# 首次使用时若结果异常，请把差异写进 .tl-devkit/问题台账.md（模板见 references/feedback.md）。

param(
    [string]$Root = "",
    [string]$Ip = "",
    [string]$Port = "6001"
)

$ErrorActionPreference = "Continue"
$fail = 0
function Ok($m)  { Write-Host "[PASS] $m" }
function Bad($m) { Write-Host "[FAIL] $m"; $script:fail++ }
function Info($m){ Write-Host "[INFO] $m" }

if (-not $Root) {
    $d = $PSScriptRoot
    for ($i = 0; $i -lt 8; $i++) {
        if (Test-Path (Join-Path $d "01-上位机")) { $Root = $d; break }
        $p = Split-Path $d -Parent
        if ($p -eq $d) { break }
        $d = $p
    }
    if (-not $Root) { $Root = (Resolve-Path "$PSScriptRoot\..\..\..").Path }
}

Write-Host "== 环境 =="
Write-Host "devkit : $Root"

# ---- Python 3.10 ----
$py = $null
foreach ($cand in @("py -3.10", "python3.10", "python")) {
    $parts = $cand.Split(" ")
    $exe = $parts[0]
    if (Get-Command $exe -ErrorAction SilentlyContinue) {
        $ver = & $exe $parts[1..($parts.Length-1)] -c "import sys;print('%d.%d'%sys.version_info[:2])" 2>$null
        if ($ver -eq "3.10") { $py = $cand; break }
    }
}
if (-not $py) { Write-Host "[FAIL] 需要 Python 3.10（绑定只提供 cp310）"; exit 2 }
Write-Host "python : $py"

$verDir = Get-ChildItem (Join-Path $Root "01-上位机") -Directory -Filter "v*" |
          Sort-Object Name -Descending | Select-Object -First 1
if (-not $verDir) { Write-Host "[FAIL] 找不到 01-上位机/v*"; exit 2 }
$inc = Join-Path $verDir.FullName "01-头文件\include"
$lib = Join-Path $verDir.FullName "02-库文件\windows"
$pylib = Join-Path $lib "python"
if (-not (Test-Path $pylib)) { Write-Host "[FAIL] 找不到 $pylib"; exit 2 }

Write-Host ""
Write-Host "== L1 语法/静态 =="
$minimal = Join-Path $PSScriptRoot "..\assets\py_minimal\main.py"
& cmd /c "$py -m py_compile `"$minimal`"" 2>$null
if ($LASTEXITCODE -eq 0) { Ok "py_minimal 语法通过" } else { Bad "py_minimal 语法失败" }

$nBad = 0
Get-ChildItem (Join-Path $verDir.FullName "04-示例\py") -Filter *.py | ForEach-Object {
    & cmd /c "$py -m py_compile `"$($_.FullName)`"" 2>$null
    if ($LASTEXITCODE -ne 0) { Info "语法失败: $($_.Name)"; $nBad++ }
}
if ($nBad -eq 0) { Ok "全部 Python 示例语法通过" } else { Bad "$nBad 个示例语法失败" }

Write-Host ""
Write-Host "== L2 导入 =="
$code = @"
import sys
sys.path.insert(0, r'$pylib')
import tl_interface as tl
v = tl.get_library_version()
assert 'Base:' in v, v
q = tl.VectorDouble([0.0]*7)
assert len(list(q)) == 7
print('[PASS] Python 绑定可用：', v)
"@
$code | & cmd /c "$py -" 
if ($LASTEXITCODE -eq 0) { Ok "Python 绑定导入/实例化通过" } else { Bad "Python 绑定导入失败（检查 VC++ 运行库 / 架构）" }

Write-Host ""
Write-Host "== L3 无硬件运行 =="
$target = if ($Ip) { $Ip } else { "127.0.0.1" }
$code2 = @"
import sys, time
sys.path.insert(0, r'$pylib')
import tl_interface as tl
try: tl.set_connect_timeout_seconds(2)
except Exception: pass
fd = tl.connect_robot('$target', '$Port')
if fd is None or fd < 0:
    print('[PASS] connect_robot ->', fd, '（无真机时这是预期结果）')
    raise SystemExit(0)
try:
    print('[INFO] get_library_version =', tl.get_library_version())
    print('[INFO] get_servo_state =', tl.get_servo_state(fd, 0))
    pos = tl.VectorDouble()
    print('[INFO] get_current_position =', tl.get_current_position(fd, 0, pos), list(pos))
finally:
    try: tl.disconnect_robot(fd)
    except Exception: pass
"@
$code2 | & cmd /c "$py -"
if ($LASTEXITCODE -eq 0) { Ok "L3 通过" } else { Bad "L3 失败" }

Write-Host ""
Write-Host "===== 汇总 ====="
if ($fail -eq 0) { Write-Host "[PASS] L1/L2/L3 全部通过"; exit 0 }
Write-Host "[FAIL] $fail 项失败"
exit 1
