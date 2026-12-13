from pathlib import Path
import gzip,shutil,sys
src,dest=map(Path,sys.argv[1:])
for f in src.rglob("*"):
    if not f.is_file() or f.name not in {"OFL.txt","warp.js","warp_bg.wasm","NotoSansSC-Regular.ttf","NotoSansSC-Bold.ttf","NotoSansSymbols2-Regular.ttf"}:continue
    t=dest/f.relative_to(src)
    t.parent.mkdir(parents=True,exist_ok=True)
    if f.suffix==".wasm":
        t=Path(str(t)+".gz")
        with gzip.GzipFile(t,'wb',compresslevel=6,mtime=0) as out,f.open('rb') as inp:shutil.copyfileobj(inp,out)
    else:shutil.copyfile(f,t)
    print(f.name,t.stat().st_size,flush=True)
