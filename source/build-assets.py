"""从 termview-web 生成纯静态资源。源码和构建说明见本仓库 README。"""
from pathlib import Path
import gzip, hashlib, json, re

root = Path(__file__).resolve().parent
web = root / 'termview-web/assets/client'
out = root.parent / 'assets'
out.mkdir(exist_ok=True)
manifest = {}

def save(name, data):
    (out/name).write_bytes(data)
    manifest[name] = {'bytes':len(data), 'sha256':hashlib.sha256(data).hexdigest()}

wasm = gzip.decompress((web/'wasm/warp_bg.wasm.gz').read_bytes())
# 只清理 Rust 诊断字符串中的绝对路径。保持字节数，避免改变数据段布局。
def remap(match):
    return b'/build/'.ljust(len(match.group(0)), b'_')
wasm = re.sub(rb'(?i)[a-z]:\\Users\\[^\\\0]+\\[^:\0\r\n]{0,280}?\\(?=warp(?:-oss)?\\target-web\\)', remap, wasm)
assert b'\\users\\' not in wasm.lower() and b'/Users/' not in wasm
packed = gzip.compress(wasm, compresslevel=6, mtime=0)
chunk = 6*1024*1024
for i in range(0,len(packed),chunk):
    save('warp.wasm.gz.part%02d'%(i//chunk),packed[i:i+chunk])
for name in ['NotoSansSC-Regular.ttf','NotoSansSC-Bold.ttf','NotoSansSymbols2-Regular.ttf']:
    save(name+'.gz',gzip.compress(next(web.rglob(name)).read_bytes(),compresslevel=9,mtime=0))
(out/'manifest.json').write_text(json.dumps(manifest, indent=2)+'\n',encoding='utf-8')
