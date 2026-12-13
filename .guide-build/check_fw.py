import urllib.request,re,sys
sys.stdout.reconfigure(encoding='utf-8')
raw=urllib.request.urlopen(urllib.request.Request('https://open.rayneo.cn/portal/guide/index.html',headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode('utf-8')
open('.guide-build/guide_raw.html','w',encoding='utf-8').write(raw)
for m in re.finditer(r'.{120}1.0.7.11.{120}',raw):
    print(repr(m.group(0)))
    print('---')