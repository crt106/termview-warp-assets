$ErrorActionPreference='Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
python bootstrap.py
if($LASTEXITCODE){throw '无法准备上游源码'}
$env:RUSTUP_TOOLCHAIN='1.100.1'
$env:CARGO_PROFILE_DEV_DEBUG='0'
$env:CARGO_PROFILE_DEV_INCREMENTAL='false'
$env:CARGO_PROFILE_DEV_DEBUG_ASSERTIONS='false'
$env:CARGO_PROFILE_DEV_OVERFLOW_CHECKS='false'
$env:CARGO_BIN_NAME='oss'
$env:WARP_APP_NAME='TermView Warp OSS'
$env:GIT_RELEASE_TAG='v'+(Get-Content VERSION -Raw).Trim()
$env:PROTOC=(Get-Command protoc.exe).Source
$env:CMAKE_POLICY_VERSION_MINIMUM='3.5'
if(!$env:LIBCLANG_PATH){$env:LIBCLANG_PATH="$env:ProgramFiles\LLVM\bin"}
$env:CC_wasm32_unknown_unknown="$PSScriptRoot\zig\clang.cmd"
$env:CXX_wasm32_unknown_unknown="$PSScriptRoot\zig\clang++.cmd"
$env:AR_wasm32_unknown_unknown="$PSScriptRoot\zig\llvm-ar.cmd"
Push-Location warp
$env:ASSET_TARGET_DIR="$PWD\target\webassets"
$env:CARGO_TARGET_DIR="$PWD\target-web"
$opts=@('-p','warp','--locked','--target','wasm32-unknown-unknown','--features','gui,release_bundle,shared_session_long_running_commands','-j','4')
cargo build @opts --lib
if($LASTEXITCODE){throw '无法构建 Warp 库'}
$syslib=(Get-ChildItem "target-web\wasm32-unknown-unknown\debug\build\arborium-sysroot" -Recurse -Filter 'libarborium_sysroot.a' | Select-Object -First 1).FullName
if(!$syslib){throw '缺少 arborium 的 wasm 系统库'}
cargo rustc @opts --bin warp-oss -- -C "link-arg=$syslib"
if($LASTEXITCODE){throw 'WASM 构建失败'}
wasm-bindgen --target web --out-dir ..\webtest\assets\client\wasm --out-name warp --remove-name-section --remove-producers-section --no-typescript target-web\wasm32-unknown-unknown\debug\warp-oss.wasm
if($LASTEXITCODE){throw 'WASM 绑定失败'}
Pop-Location
python fonts.py
if($LASTEXITCODE){throw '字体准备失败'}
python pack-web.py webtest termview-web
if($LASTEXITCODE){throw '打包失败'}
