"""准备独立的上游工作目录。只接受固定修订，不覆盖已有修改。"""
import subprocess,sys,os
from pathlib import Path
here=Path(__file__).resolve().parent
os.chdir(here)
ref=(here/'WARP_REV').read_text().strip()
assert len(ref)==40 and all(c in '0123456789abcdef' for c in ref)
dst=here/'warp'
def git(*args,check=True):
    return subprocess.run(['git','-C',str(dst),*args],check=check,stdout=subprocess.PIPE,text=True)
if not dst.exists():
    dst.mkdir()
    git('init','-q')
    git('config','core.autocrlf','false')
    git('remote','add','origin','https://github.com/warpdotdev/warp.git')
    git('fetch','--no-tags','--depth=1','origin',ref)
    git('checkout','--detach',ref)
if git('rev-parse','HEAD').stdout.strip()!=ref:
    sys.exit('warp/ 的上游版本不匹配。请使用新的空目录构建。')
patch=str(here/'warp.patch')
if not git('status','--porcelain','--untracked-files=normal').stdout.strip():
    git('apply','--check',patch)
    git('apply',patch)
elif git('apply','--reverse','--check',patch,check=False).returncode:
    sys.exit('工作区中存在不兼容的修改，请换一个空目录。')
print('Warp OSS + TermView',ref)
