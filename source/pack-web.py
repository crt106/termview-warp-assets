from pathlib import Path
import gzip,shutil,sys
src,dest=map(Path,sys.argv[1:])
socket_hook="""// TermView: the native controls share the viewer's existing connection.
let sessionListener;
export function onTermViewSocket(fn) { sessionListener = fn; }
function openWarpSocket(...args) {
    const ws = new WebSocket(...args);
    if (sessionListener) sessionListener(ws);
    return ws;
}

"""
for f in src.rglob("*"):
    if not f.is_file() or f.name not in {"OFL.txt","warp.js","warp_bg.wasm","NotoSansSC-Regular.ttf","NotoSansSC-Bold.ttf","NotoSansSymbols2-Regular.ttf"}:continue
    t=dest/f.relative_to(src)
    t.parent.mkdir(parents=True,exist_ok=True)
    if f.suffix==".wasm":
        t=Path(str(t)+".gz")
        with gzip.GzipFile(t,'wb',compresslevel=6,mtime=0) as out,f.open('rb') as inp:shutil.copyfileobj(inp,out)
    elif f.name=='warp.js':
        js=f.read_text(encoding='utf8')
        if 'export function onTermViewSocket(' not in js:
            marker='const ret = new WebSocket('
            if js.count(marker)!=2:raise ValueError('请检查新版 WebSocket 绑定')
            js=socket_hook+js.replace(marker,'const ret = openWarpSocket(')
        t.write_text(js,encoding='utf8',newline='\n')
    else:shutil.copyfile(f,t)
    print(f.name,t.stat().st_size,flush=True)
