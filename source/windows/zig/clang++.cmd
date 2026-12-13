@echo off
setlocal
set args=%*
zig.exe c++ %args:wasm32-unknown-unknown" =wasm32-freestanding" % --target=wasm32-freestanding
