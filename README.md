# TermView Warp 网页渲染资源

这里存放自建分享网页所用的 Warp OSS WebAssembly 渲染程序和字体。基于固定的 Warp OSS 版本，包含 TermView 的原生按键编码、光标定位和浏览器本地滚动改动。原生视图按分享端的行列数恢复画面，浏览端可移动视口或直接回到末行。资源包独立于终端连接。下载这些文件无需登录，仓库不接收会话、邀请或服务器配置。

## 源码与许可

Warp OSS 版权所有 © 2020–2026 Denver Technologies, Inc.，本项目为独立修改版。详见 [AGPL](LICENSE-AGPL) 与 [MIT](LICENSE-MIT)。[固定版本的完整上游源码](https://github.com/warpdotdev/warp/tree/8bf2b55477e2449fe34adbfa03e774706fa45a86) 加上 [对应变更](source/warp.patch) 即为本渲染器使用的 Warp 源码。运行 source/bootstrap.py 会获取固定提交并应用变更。第三方依赖及版本由上游 Cargo.lock 和补丁固定。字体来自 [Noto Sans SC](https://github.com/google/fonts/tree/main/ofl/notosanssc) 和 [Noto Sans Symbols 2](https://github.com/google/fonts/tree/main/ofl/notosanssymbols2)，分别附有 [中文字体许可](OFL-SC.txt) 与 [符号字体许可](OFL-Symbols.txt)。

## 构建

在 Windows x64 的 Visual Studio 2022 开发者 PowerShell 中使用 Git、Git LFS、Python 3.11+ 与 fonttools、brotli，安装 Rust 1.100.1、wasm32-unknown-unknown、wasm-bindgen-cli 0.2.117、CMake、Ninja、LLVM libclang、protoc 与 Zig 0.14.1。准备约 50 GB 空间。在 source 目录运行以下命令。

```powershell
pwsh -File windows/build-web.ps1
python build-assets.py
```

脚本清除二进制诊断字符串中的本机构建路径，压缩并分块。按文件名顺序拼接 warp.wasm.gz.part 文件后做一次 gzip 解压。字体逐个解压。校验摘要针对各下载文件的压缩字节。重新构建时编译器、字体版本或压缩库差异都可能改变摘要。
