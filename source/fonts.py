from pathlib import Path
import urllib.request as req,concurrent.futures as cf
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import io
base='https://raw.githubusercontent.com/google/fonts/main/ofl/'
def fonts(name):
    key,folder,file=name
    d=Path('webtest/assets/client/static/fallback-fonts')/folder
    d.mkdir(parents=True,exist_ok=True)
    for fn in ('OFL.txt',file):
        data=req.urlopen(base+key+"/"+fn,timeout=90).read()
        if fn.endswith(".txt"):(d/fn).write_bytes(data);continue
        if '%5B' in file:
            for weight,label in [(400,'Regular'),(700,'Bold')]:
                tt=TTFont(io.BytesIO(data))
                instantiateVariableFont(tt,{'wght':weight},inplace=True,updateFontNames=True)
                tt.save(str(d/('NotoSansSC-'+label+'.ttf')))
        else:(d/fn).write_bytes(data)
    print('ok',folder)
with cf.ThreadPoolExecutor(2) as e:
 list(e.map(fonts,[('notosanssc','noto-sans-sc','NotoSansSC%5Bwght%5D.ttf'),('notosanssymbols2','noto-sans-symbols-2','NotoSansSymbols2-Regular.ttf')]))
