# TL SDK 三级自检（Windows PowerShell）
#   L1 语法   L2 编译链接/导入   L3 无硬件运行（到"连接失败"即通过）
#
# 用法：
#   powershell -ExecutionPolicy Bypass -File check_build_windows.ps1 -Root <devkit>
#   powershell -ExecutionPolicy Bypass -File check_build_windows.ps1 -Root <devkit> -Ip 192.168.1.13
#
# 退出码：0 全通过；1 有失败；2 环境不满足
#
# 状态（2026-12-05）：已在 Windows 10 x64 / PS 5.1 / Python 3.10.22 实机跑通 L1/L2/L3。
#   - 本文件必须以 UTF-8 with BOM 保存，否则 PS 5.1 按 GBK 解析会直接报语法错
#   - 无 py 启动器时用 -Python <python.exe> 指定解释器（如 conda/venv）
#   - L2 含 C++：装了 cmake + MSVC（VS Build Tools）就用 assets/cmake_minimal 编译一次，
#     未装 cmake 时自动跳过（不判失败）
#   - Windows 绑定缺陷：先 set_connect_timeout_seconds() 再连失败会原生崩溃(0xC0000005)，
#     故默认不设超时；只有给了 -Ip 才设，让"无真机"走快速失败路径正常返回 -1
# 首次使用时若结果异常，请把差异写进 .tl-devkit/问题台账.md（模板见 references/feedback.md）。

param(
    [string]$Root = "",
    [string]$Ip = "",
    [string]$Port = "6001",
    [string]$Python = ""
)

# 本文件必须保存为 UTF-8 with BOM：Windows PowerShell 5.1 对无 BOM 的 .ps1 按 ANSI(cp936/GBK)
# 解析，含中文的脚本会直接解析失败（双字节字符会吞掉后面的引号/括号）。
# 运行时统一控制台编码，避免 Python 输出与 PS 输出互相乱码。
try {
    # 跟随当前控制台编码（zh-CN 通常是 cp936）：既保证含中文的路径/代码能正确传给 Python
    # （PS 5.1 的 $OutputEncoding 默认是 ASCII，会把中文变成 '?'），
    # 也让 SDK 原生层直接打印的 GBK 中文不乱码。
    $consoleEnc = [Console]::OutputEncoding
    if (-not $consoleEnc) { $consoleEnc = [System.Text.Encoding]::Default }
    $OutputEncoding = $consoleEnc
    $env:PYTHONIOENCODING = $consoleEnc.WebName
    # .pyc 写到临时目录，避免在交付目录生成 __pycache__（会破坏文件清单校验值）
    $env:PYTHONPYCACHEPREFIX = Join-Path $env:TEMP "tl_devkit_pycache"
} catch { }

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
# 统一转绝对路径：相对路径 + 中文目录 + 管道传参容易翻车
$Root = (Resolve-Path $Root).Path

Write-Host "== 环境 =="
Write-Host "devkit : $Root"

# ---- Python 3.10 ----
# 返回 @{Exe=..; Args=@(..)} 或 $null。无 py 启动器（如 conda/venv）时用 -Python 显式指定。
function Resolve-Py310([string]$spec) {
    $parts = $spec.Split(" ", [System.StringSplitOptions]::RemoveEmptyEntries)
    if (-not $parts) { return $null }
    if (-not (Get-Command $parts[0] -ErrorAction SilentlyContinue)) { return $null }
    $fixed = @()
    if ($parts.Length -gt 1) { $fixed = @($parts[1..($parts.Length - 1)]) }
    $ver = (& $parts[0] @fixed -c "import sys;print('%d.%d'%sys.version_info[:2])" 2>$null |
            Select-Object -Last 1)
    if ("$ver".Trim() -ne "3.10") { return $null }
    return @{ Exe = $parts[0]; Args = $fixed }
}

$pyInfo = $null
$cands = @()
if ($Python) { $cands += $Python }
$cands += @("py -3.10", "python3.10", "python")
foreach ($cand in $cands) {
    $pyInfo = Resolve-Py310 $cand
    if ($pyInfo) { break }
}
if (-not $pyInfo) {
    Write-Host "[FAIL] 需要 Python 3.10（绑定只提供 cp310）。无 py 启动器时用 -Python <python.exe> 指定"
    exit 2
}
$pyExe = $pyInfo.Exe
$pyArgs = @($pyInfo.Args)
$pyFull = (& $pyExe @pyArgs -c "import sys;print(sys.executable)" 2>$null)
Write-Host "python : $pyExe $($pyArgs -join ' ')"
Write-Host "path   : $pyFull"

$verDir = Get-ChildItem (Join-Path $Root "01-上位机") -Directory -Filter "v*" |
          Sort-Object Name -Descending | Select-Object -First 1
if (-not $verDir) { Write-Host "[FAIL] 找不到 01-上位机/v*"; exit 2 }
$inc = Join-Path $verDir.FullName "01-头文件\include"
$lib = Join-Path $verDir.FullName "02-库文件\windows"
$pylib = Join-Path $lib "python"
if (-not (Test-Path $pylib)) { Write-Host "[FAIL] 找不到 $pylib"; exit 2 }
$pylib = (Resolve-Path $pylib).Path
Write-Host "pylib  : $pylib"

Write-Host ""
Write-Host "== L1 语法/静态 =="
$minimal = Join-Path $PSScriptRoot "..\assets\py_minimal\main.py"
& $pyExe @pyArgs -m py_compile "$minimal" 2>$null
if ($LASTEXITCODE -eq 0) { Ok "py_minimal 语法通过" } else { Bad "py_minimal 语法失败" }

$nBad = 0
Get-ChildItem (Join-Path $verDir.FullName "04-示例\py") -Filter *.py | ForEach-Object {
    & $pyExe @pyArgs -m py_compile "$($_.FullName)" 2>$null
    if ($LASTEXITCODE -ne 0) { Info "语法失败: $($_.Name)"; $nBad++ }
}
if ($nBad -eq 0) { Ok "全部 Python 示例语法通过" } else { Bad "$nBad 个示例语法失败" }

Write-Host ""
Write-Host "== L2 导入 =="
# 探针脚本一律写临时 .py 文件、中文路径走 argv：PS 5.1 的管道编码在 UTF-8 / GBK
# 控制台之间不可靠（含中文的代码经 stdin 传给 python 会报 Non-UTF-8 code）
$probeDir = Join-Path $env:TEMP ("tl_probe_" + [guid]::NewGuid().ToString("N").Substring(0, 8))
New-Item -ItemType Directory -Force -Path $probeDir | Out-Null
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
$l2 = Join-Path $probeDir "l2_import.py"
[System.IO.File]::WriteAllText($l2, @'
import sys
sys.path.insert(0, sys.argv[1])
import tl_interface as tl
v = tl.get_library_version()
assert 'Base:' in v, v
q = tl.VectorDouble([0.0] * 7)
assert len(list(q)) == 7
print('[PASS] Python binding OK:', v)
'@, $utf8NoBom)
& $pyExe @pyArgs "$l2" "$pylib"
if ($LASTEXITCODE -eq 0) { Ok "Python 绑定导入/实例化通过" } else { Bad "Python 绑定导入失败（检查 VC++ 运行库 / 架构）" }

# ---- C++ 编译链接（与 check_build_linux.sh 的 L2 对齐）----
# 只编译链接，不运行：避免无真机时触发连接路径
$cmakeExe = (Get-Command cmake -ErrorAction SilentlyContinue).Source
if (-not $cmakeExe) {
    # VS Build Tools 自带的 cmake 不进 PATH，按 vswhere 找
    $vswhere = Join-Path ${env:ProgramFiles(x86)} "Microsoft Visual Studio\Installer\vswhere.exe"
    if (Test-Path $vswhere) {
        $vsRoot = & $vswhere -latest -products * -property installationPath 2>$null
        if ($vsRoot) {
            $cand = Join-Path $vsRoot "Common7\IDE\CommonExtensions\Microsoft\CMake\CMake\bin\cmake.exe"
            if (Test-Path $cand) { $cmakeExe = $cand }
        }
    }
}
if ($cmakeExe) {
    $cppAssets = Join-Path $PSScriptRoot "..\assets\cmake_minimal"
    $buildDir = Join-Path $env:TEMP ("tl_minimal_" + [guid]::NewGuid().ToString("N").Substring(0, 8))
    New-Item -ItemType Directory -Force -Path $buildDir | Out-Null
    $log = Join-Path $buildDir "cmake.log"
    Write-Host "cmake : $cmakeExe $((& $cmakeExe --version | Select-Object -First 1))"
    & $cmakeExe -S "$cppAssets" -B "$buildDir" "-DTL_SDK_INCLUDE=$inc" "-DTL_SDK_LIB=$lib" *> $log
    if ($LASTEXITCODE -eq 0) { & $cmakeExe --build "$buildDir" --config Release *>> $log }
    if ($LASTEXITCODE -eq 0) {
        Ok "C++ 最小工程编译链接通过"
    } else {
        Bad "C++ 最小工程构建失败（日志：$log）"
        Get-Content $log -Tail 20 -ErrorAction SilentlyContinue | ForEach-Object { Write-Host "    $_" }
    }
} else {
    Info "未装 cmake / VS Build Tools，跳过 C++ L2"
}

Write-Host ""
Write-Host "== L3 无硬件运行 =="
# 已知 Windows 绑定缺陷（2026-12-05 实测）：先 set_connect_timeout_seconds() 再连
# "本机未监听端口"，会在原生层崩溃（0xC0000005），拿不到 -1。
# 因此默认（无 -Ip）不设超时，走快速失败路径正常返回 -1；只有给了 -Ip 才设超时。
$target = if ($Ip) { $Ip } else { "127.0.0.1" }
$toSec = if ($Ip) { 2 } else { 0 }
Write-Host "target : $target : $Port (connect timeout = $toSec s)"
$l3 = Join-Path $probeDir "l3_connect.py"
[System.IO.File]::WriteAllText($l3, @'
import sys
sys.path.insert(0, sys.argv[1])
import tl_interface as tl
to = int(sys.argv[2])
if to > 0:
    try: tl.set_connect_timeout_seconds(to)
    except Exception: pass
fd = tl.connect_robot(sys.argv[3], sys.argv[4])
if fd is None or fd < 0:
    print('[PASS] connect_robot ->', fd, '(expected when no controller is reachable)')
    raise SystemExit(0)
try:
    print('[INFO] get_library_version =', tl.get_library_version())
    print('[INFO] get_servo_state =', tl.get_servo_state(fd, 0))
    pos = tl.VectorDouble()
    print('[INFO] get_current_position =', tl.get_current_position(fd, 0, pos), list(pos))
finally:
    try: tl.disconnect_robot(fd)
    except Exception: pass
'@, $utf8NoBom)
& $pyExe @pyArgs "$l3" "$pylib" "$toSec" "$target" "$Port"
if ($LASTEXITCODE -eq 0) { Ok "L3 通过" } else { Bad "L3 失败" }

Write-Host ""
Write-Host "===== 汇总 ====="
Remove-Item -Recurse -Force $probeDir -ErrorAction SilentlyContinue
if ($fail -eq 0) { Write-Host "[PASS] L1/L2/L3 全部通过"; exit 0 }
Write-Host "[FAIL] $fail 项失败"
exit 1
